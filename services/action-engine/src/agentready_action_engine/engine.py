"""Action Engine — execute already-authorized actions via adapters."""

from __future__ import annotations

import concurrent.futures
from typing import Any, Callable
from uuid import UUID

from agentready_action_engine.adapters.demo_business import AdapterError, DemoBusinessAdapter
from agentready_action_engine.adapters.protocol import BusinessAdapter
from agentready_action_engine.auth_context import validate_authorization_context
from agentready_action_engine.idempotency import InMemoryIdempotencyStore
from agentready_action_engine.schema_validation import validate_against_schema
from agentready_action_engine.types import (
    AuthorizedExecutionRequest,
    EngineDenial,
    EngineResult,
)


class ActionEngine:
    """
    Executes registered actions after AuthN→AuthZ→Policy→Approval (when required).

    MUST NOT authorize, interpret agent permission claims, bypass policy/approval,
    grant permissions, or act as a second policy engine.
    """

    def __init__(
        self,
        *,
        adapter: BusinessAdapter,
        registry_reader: Callable[[UUID, str], Any] | None = None,
        discovery_builder: Callable[[UUID], dict[str, Any]] | None = None,
        capability_lister: Callable[[UUID], dict[str, Any]] | None = None,
        idempotency: InMemoryIdempotencyStore | None = None,
        timeout_seconds: float = 5.0,
        read_retries: int = 1,
    ) -> None:
        self._adapter = adapter
        self._registry_reader = registry_reader
        self._discovery_builder = discovery_builder
        self._capability_lister = capability_lister
        self._idempotency = idempotency or InMemoryIdempotencyStore()
        self._timeout_seconds = timeout_seconds
        self._read_retries = max(0, read_retries)

    def execute(self, req: AuthorizedExecutionRequest) -> EngineResult | EngineDenial:
        denial = validate_authorization_context(req)
        if denial is not None:
            return denial

        in_err = validate_against_schema(req.params, req.input_schema, which="input")
        if in_err is not None:
            return in_err

        # Idempotency for Level 4 EXECUTE
        if req.access_level >= 4:
            if not req.idempotency_key:
                return EngineDenial(
                    code="IDEMPOTENCY_KEY_REQUIRED",
                    message="Idempotency-Key is required for EXECUTE actions",
                    http_status=400,
                    details={"component": "action_engine"},
                )
            prior = self._idempotency.check_or_conflict(
                organization_id=req.organization_id,
                action_name=req.action_name,
                key=req.idempotency_key,
                params=req.params,
            )
            if isinstance(prior, EngineDenial):
                return prior
            if isinstance(prior, EngineResult):
                return prior

        try:
            payload = self._invoke_with_timeout_retry(req)
        except AdapterError as exc:
            return EngineDenial(
                code=exc.code,
                message=exc.message,
                http_status=exc.http_status,
                details={"component": "adapter"},
            )
        except TimeoutError:
            return EngineDenial(
                code="ACTION_TIMEOUT",
                message="Action execution timed out",
                http_status=504,
                retryable=req.access_level < 4,
                details={"component": "action_engine", "timeout_seconds": self._timeout_seconds},
            )
        except Exception as exc:  # pragma: no cover - safety net
            return EngineDenial(
                code="EXECUTION_FAILED",
                message="Action execution failed",
                http_status=500,
                details={"component": "action_engine", "error_type": type(exc).__name__},
            )

        if not isinstance(payload, dict):
            return EngineDenial(
                code="OUTPUT_VALIDATION_FAILED",
                message="Adapter returned non-object payload",
                http_status=500,
                details={"component": "action_engine"},
            )

        out_err = validate_against_schema(payload, req.output_schema, which="output")
        if out_err is not None:
            return out_err

        committed = req.access_level >= 4 or req.action_name == "prepare_booking"
        # prepare creates approval record (side effect) but not final booking.
        if req.action_name == "prepare_booking":
            committed = True
        if req.access_level < 3:
            committed = False

        result = EngineResult(payload=payload, side_effect_committed=committed)
        if req.access_level >= 4 and req.idempotency_key:
            self._idempotency.remember(
                organization_id=req.organization_id,
                action_name=req.action_name,
                key=req.idempotency_key,
                params=req.params,
                result=result,
            )
        return result

    def _invoke_with_timeout_retry(self, req: AuthorizedExecutionRequest) -> dict[str, Any]:
        attempts = 1 + (self._read_retries if req.access_level < 3 else 0)
        last_exc: Exception | None = None
        for _ in range(attempts):
            try:
                return self._invoke_once(req)
            except TimeoutError as exc:
                last_exc = exc
                if req.access_level >= 3:
                    raise
            except AdapterError:
                raise
        assert last_exc is not None
        raise last_exc

    def _invoke_once(self, req: AuthorizedExecutionRequest) -> dict[str, Any]:
        def _call() -> dict[str, Any]:
            if req.action_name == "get_discovery":
                if self._discovery_builder is None:
                    raise AdapterError("COMPONENT_NOT_IMPLEMENTED", "Discovery builder missing", 501)
                return self._discovery_builder(req.organization_id)
            if req.action_name == "list_capabilities":
                if self._capability_lister is None:
                    raise AdapterError("COMPONENT_NOT_IMPLEMENTED", "Capability lister missing", 501)
                return self._capability_lister(req.organization_id)
            return self._adapter.invoke(
                organization_id=req.organization_id,
                action_name=req.action_name,
                params=req.params,
                approval_id=req.auth.approval_id,
                agent_id=req.auth.agent_id,
                request_id=req.request_id,
            )

        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
            fut = pool.submit(_call)
            try:
                return fut.result(timeout=self._timeout_seconds)
            except concurrent.futures.TimeoutError as exc:
                raise TimeoutError("action timed out") from exc


def build_demo_engine(
    *,
    registry: Any,
    timeout_seconds: float = 5.0,
    approval_lifecycle: Any | None = None,
    domain: Any | None = None,
) -> tuple[ActionEngine, DemoBusinessAdapter]:
    """Compose Action Engine with demo-business adapter + registry reads."""

    from agentready_registry.service import list_capability_summaries

    adapter = DemoBusinessAdapter(approval_lifecycle=approval_lifecycle, domain=domain)

    def discovery(org_id: UUID) -> dict[str, Any]:
        return registry.build_discovery_document(org_id)

    def caps(org_id: UUID) -> dict[str, Any]:
        return list_capability_summaries(registry, org_id)

    engine = ActionEngine(
        adapter=adapter,
        discovery_builder=discovery,
        capability_lister=caps,
        timeout_seconds=timeout_seconds,
        read_retries=1,
    )
    return engine, adapter
