"""Boundary protocols and fail-closed Stage 6 implementations.

AuthN, AuthZ, Policy, Approval, Execution, and Audit are separate concerns.
An LLM MUST NEVER implement these protocols for authorization decisions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol, runtime_checkable

from agentready_gateway.domain.types import (
    ActionDescriptor,
    BoundaryDenial,
    PipelineContext,
    PolicyDecision,
    Principal,
)


def _not_implemented(component: str) -> BoundaryDenial:
    return BoundaryDenial(
        code="COMPONENT_NOT_IMPLEMENTED",
        message=(
            f"Boundary '{component}' is not implemented in this runtime. "
            "AgentReady fails closed: the request is denied."
        ),
        http_status=501,
        retryable=False,
        component=component,
        details={"stage": 6, "fail_closed": True},
    )


@runtime_checkable
class Authenticator(Protocol):
    def authenticate(self, ctx: PipelineContext) -> Principal | BoundaryDenial: ...


@runtime_checkable
class Authorizer(Protocol):
    def authorize(self, ctx: PipelineContext) -> None | BoundaryDenial: ...


@runtime_checkable
class PolicyEngine(Protocol):
    def evaluate(self, ctx: PipelineContext) -> PolicyDecision | BoundaryDenial: ...


@runtime_checkable
class ApprovalService(Protocol):
    def evaluate(self, ctx: PipelineContext) -> None | BoundaryDenial: ...


@dataclass(slots=True)
class ExecutionResult:
    payload: dict[str, Any]
    side_effect_committed: bool = False


@runtime_checkable
class ExecutionHandoff(Protocol):
    def execute(self, ctx: PipelineContext) -> ExecutionResult | BoundaryDenial: ...


@dataclass(slots=True)
class AuditEvent:
    request_id: str
    correlation_id: str
    business_id: str
    action_name: str | None
    outcome: str
    code: str | None = None
    component: str | None = None
    organization_id: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


@runtime_checkable
class AuditWriter(Protocol):
    def write(self, event: AuditEvent) -> None: ...


@runtime_checkable
class RateLimiter(Protocol):
    def check(self, ctx: PipelineContext) -> None | BoundaryDenial: ...


class FailClosedAuthenticator:
    """Stage 6 default — no authentication runtime. Explicit deny."""

    def authenticate(self, ctx: PipelineContext) -> Principal | BoundaryDenial:
        return _not_implemented("authn")


class FailClosedAuthorizer:
    def authorize(self, ctx: PipelineContext) -> None | BoundaryDenial:
        return _not_implemented("authz")


class FailClosedPolicyEngine:
    """Policy is platform code, never an LLM. Stage 6: fail closed."""

    def evaluate(self, ctx: PipelineContext) -> PolicyDecision | BoundaryDenial:
        return _not_implemented("policy")


class FailClosedApprovalService:
    def evaluate(self, ctx: PipelineContext) -> None | BoundaryDenial:
        return _not_implemented("approval")


class FailClosedExecutionHandoff:
    def execute(self, ctx: PipelineContext) -> ExecutionResult | BoundaryDenial:
        return _not_implemented("execution")


class InMemoryAuditWriter:
    """Stage 6 audit sink — process-local only. NOT durable production audit."""

    def __init__(self) -> None:
        self.events: list[AuditEvent] = []

    def write(self, event: AuditEvent) -> None:
        self.events.append(event)


class ConfigurableRateLimiter:
    """Optional simple per-business fixed window. Disabled by default (honest)."""

    def __init__(self, *, per_minute: int, enforced: bool) -> None:
        self._per_minute = per_minute
        self._enforced = enforced
        self._hits: dict[str, list[float]] = {}

    def check(self, ctx: PipelineContext) -> None | BoundaryDenial:
        ctx.rate_limit_enforced = self._enforced
        if not self._enforced:
            ctx.meta["rate_limit"] = {
                "enforced": False,
                "note": "Rate limiting not enforced in this runtime configuration",
            }
            return None

        import time

        key = str(ctx.business_id)
        now = time.time()
        window_start = now - 60.0
        bucket = [t for t in self._hits.get(key, []) if t >= window_start]
        if len(bucket) >= self._per_minute:
            return BoundaryDenial(
                code="RATE_LIMITED",
                message="Too many requests for this business interface",
                http_status=429,
                retryable=True,
                component="rate_limit",
                details={"limit_per_minute": self._per_minute},
            )
        bucket.append(now)
        self._hits[key] = bucket
        ctx.meta["rate_limit"] = {"enforced": True, "limit_per_minute": self._per_minute}
        return None


def resolve_action_descriptor(ctx: PipelineContext) -> ActionDescriptor | BoundaryDenial:
    """Deprecated: gateway pipeline uses registry_adapter.resolve_action_via_registry."""
    from agentready_gateway.domain.catalog import resolve_action

    if not ctx.action_name:
        return BoundaryDenial(
            code="VALIDATION_FAILED",
            message="action_name is required",
            http_status=400,
            component="validation",
        )
    action = resolve_action(ctx.action_name)
    if action is None:
        return BoundaryDenial(
            code="ACTION_NOT_FOUND",
            message=f"Unknown action '{ctx.action_name}'",
            http_status=404,
            component="capability_resolution",
            details={"action_name": ctx.action_name},
        )
    return action
