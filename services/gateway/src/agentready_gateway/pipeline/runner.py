"""Gateway request pipeline runner."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol
from uuid import uuid4

from agentready_gateway.boundaries.protocols import (
    ApprovalService,
    AuditEvent,
    AuditWriter,
    Authenticator,
    Authorizer,
    ExecutionHandoff,
    PolicyEngine,
    RateLimiter,
)
from agentready_gateway.domain.types import (
    AccessLevel,
    BoundaryDenial,
    PipelineContext,
    PolicyDecision,
)
from agentready_gateway.http.envelopes import Envelope, error_envelope, success_envelope
from agentready_gateway.http.errors import denial_to_error
from agentready_gateway.http.validation import validate_and_sanitize_body, validate_result_payload
from agentready_gateway.registry_adapter import resolve_action_via_registry


class _RegistryLike(Protocol):
    def resolve_action(self, organization_id, action_name, *, require_enabled=True): ...

    def get_organization_state(self, organization_id): ...


@dataclass(slots=True)
class PipelineDependencies:
    authenticator: Authenticator
    authorizer: Authorizer
    policy_engine: PolicyEngine
    approval_service: ApprovalService
    execution: ExecutionHandoff
    audit: AuditWriter
    rate_limiter: RateLimiter
    aas_version: str
    registry: _RegistryLike


@dataclass(slots=True)
class PipelineOutcome:
    envelope: Envelope
    http_status: int
    ctx: PipelineContext


def new_request_ids(correlation_header: str | None) -> tuple[str, str]:
    request_id = f"req_{uuid4().hex}"
    if correlation_header and correlation_header.strip():
        correlation_id = correlation_header.strip()[:128]
    else:
        correlation_id = f"corr_{uuid4().hex}"
    return request_id, correlation_id


class GatewayPipeline:
    """
    Agent → AuthN → AuthZ → Policy → Approval(when required) → Action Engine → Audit.

    Action Engine must never authorize; pipeline sets completion flags for fail-closed checks.
    """

    def __init__(self, deps: PipelineDependencies) -> None:
        self._deps = deps

    def run(
        self,
        *,
        business_id: Any,
        action_name: str | None,
        headers: dict[str, str],
        body: dict[str, Any] | None,
        correlation_header: str | None,
    ) -> PipelineOutcome:
        request_id, correlation_id = new_request_ids(correlation_header)
        header_map = {k.lower(): v for k, v in headers.items()}
        ctx = PipelineContext(
            request_id=request_id,
            correlation_id=correlation_id,
            business_id=business_id,
            action_name=action_name,
            raw_headers=header_map,
            raw_body=body,
            idempotency_key=header_map.get("idempotency-key"),
        )

        def deny(denial: BoundaryDenial, *, policy: str | None = None) -> PipelineOutcome:
            self._audit(ctx, outcome="denied", denial=denial)
            return PipelineOutcome(
                envelope=error_envelope(
                    request_id=ctx.request_id,
                    correlation_id=ctx.correlation_id,
                    aas_version=self._deps.aas_version,
                    error=denial_to_error(denial),
                    policy_decision=policy,
                    meta=dict(ctx.meta),
                ),
                http_status=denial.http_status,
                ctx=ctx,
            )

        v_err = validate_and_sanitize_body(ctx, body)
        if v_err is not None:
            return deny(v_err)

        rl = self._deps.rate_limiter.check(ctx)
        if rl is not None:
            return deny(rl)

        authn = self._deps.authenticator.authenticate(ctx)
        if isinstance(authn, BoundaryDenial):
            return deny(authn)
        ctx.principal = authn
        ctx.authn_completed = True
        if ctx.principal.organization_id != ctx.business_id:
            return deny(
                BoundaryDenial(
                    code="TENANT_MISMATCH",
                    message="Authenticated tenant does not match business_id path",
                    http_status=403,
                    component="authn",
                    details={"fail_closed": True},
                )
            )

        authz = self._deps.authorizer.authorize(ctx)
        if authz is not None:
            return deny(authz)
        ctx.authz_completed = True

        policy = self._deps.policy_engine.evaluate(ctx)
        if isinstance(policy, BoundaryDenial):
            return deny(policy)
        ctx.policy_decision = policy
        if policy is PolicyDecision.DENY:
            return deny(
                BoundaryDenial(
                    code="POLICY_DENIED",
                    message="Policy denied this action",
                    http_status=403,
                    component="policy",
                ),
                policy=policy.value,
            )
        ctx.policy_completed = True

        action = resolve_action_via_registry(self._deps.registry, ctx)
        if isinstance(action, BoundaryDenial):
            return deny(action, policy=ctx.policy_decision.value if ctx.policy_decision else None)
        ctx.action = action
        ctx.meta["capability"] = action.capability
        ctx.meta["access_level"] = int(action.access_level)
        ctx.meta["resolution_source"] = "capability_registry"

        needs_approval = (
            action.requires_approval_boundary
            or action.access_level is AccessLevel.EXECUTE
            or policy is PolicyDecision.REQUIRES_APPROVAL
        )
        if needs_approval and (
            policy is PolicyDecision.REQUIRES_APPROVAL or action.requires_approval_boundary
        ):
            appr = self._deps.approval_service.evaluate(ctx)
            if appr is not None:
                return deny(
                    appr,
                    policy=ctx.policy_decision.value if ctx.policy_decision else None,
                )

        if policy is PolicyDecision.REQUIRES_APPROVAL and not ctx.approval_validated:
            return deny(
                BoundaryDenial(
                    code="APPROVAL_REQUIRED",
                    message="Policy requires approval before Action Engine execution",
                    http_status=403,
                    component="approval",
                    details={"fail_closed": True},
                ),
                policy=policy.value,
            )

        if action.requires_approval_boundary and not ctx.approval_validated:
            # prepare_booking has requires_approval_boundary=False; book_appointment True.
            return deny(
                BoundaryDenial(
                    code="APPROVAL_REQUIRED",
                    message="Approval boundary not satisfied before Action Engine",
                    http_status=403,
                    component="approval",
                    details={"fail_closed": True},
                ),
                policy=ctx.policy_decision.value if ctx.policy_decision else None,
            )

        exec_result = self._deps.execution.execute(ctx)
        if isinstance(exec_result, BoundaryDenial):
            return deny(
                exec_result,
                policy=ctx.policy_decision.value if ctx.policy_decision else None,
            )

        r_err = validate_result_payload(exec_result.payload)
        if r_err is not None:
            return deny(
                r_err,
                policy=ctx.policy_decision.value if ctx.policy_decision else None,
            )

        self._audit(ctx, outcome="success", denial=None)
        return PipelineOutcome(
            envelope=success_envelope(
                request_id=ctx.request_id,
                correlation_id=ctx.correlation_id,
                aas_version=self._deps.aas_version,
                result=exec_result.payload,
                policy_decision=ctx.policy_decision.value if ctx.policy_decision else None,
                meta=dict(ctx.meta),
            ),
            http_status=200,
            ctx=ctx,
        )

    def _audit(
        self,
        ctx: PipelineContext,
        *,
        outcome: str,
        denial: BoundaryDenial | None,
    ) -> None:
        self._deps.audit.write(
            AuditEvent(
                request_id=ctx.request_id,
                correlation_id=ctx.correlation_id,
                business_id=str(ctx.business_id),
                action_name=ctx.action_name,
                outcome=outcome,
                code=denial.code if denial else None,
                component=denial.component if denial else None,
                organization_id=str(ctx.principal.organization_id) if ctx.principal else None,
                extra={
                    "rate_limit_enforced": ctx.rate_limit_enforced,
                    "stripped_keys": list(ctx.stripped_client_authority_keys),
                    "approval_validated": ctx.approval_validated,
                    "authz_completed": ctx.authz_completed,
                    "policy_completed": ctx.policy_completed,
                },
            )
        )
