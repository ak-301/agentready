"""Gateway adapters for AuthZ and Policy (separate concerns)."""

from __future__ import annotations

from uuid import UUID

from agentready_gateway.domain.types import BoundaryDenial, PipelineContext, PolicyDecision
from agentready_policy.authz import AuthorizationDenial, GrantAuthorizer
from agentready_policy.engine import PlatformPolicyEngine
from agentready_policy.types import PolicyDecision as EngineDecision


class GatewayGrantAuthorizer:
    """AuthZ boundary for the gateway pipeline."""

    def __init__(self, inner: GrantAuthorizer) -> None:
        self._inner = inner

    def authorize(self, ctx: PipelineContext) -> None | BoundaryDenial:
        if ctx.principal is None:
            return BoundaryDenial(
                code="UNAUTHENTICATED",
                message="Authorization requires authenticated principal",
                http_status=401,
                component="authz",
                details={"fail_closed": True},
            )
        try:
            self._inner.authorize(
                request_id=ctx.request_id,
                organization_id=ctx.principal.organization_id,
                agent_id=UUID(ctx.principal.agent_id),
                action_name=ctx.action_name,
            )
        except AuthorizationDenial as exc:
            return BoundaryDenial(
                code=exc.code,
                message=exc.message,
                http_status=exc.http_status,
                component="authz",
                details={"fail_closed": True, "stage": 10},
            )
        ctx.meta["authz"] = "granted"
        return None


class GatewayPolicyEngine:
    """Policy boundary for the gateway pipeline — not AuthN/AuthZ."""

    def __init__(self, inner: PlatformPolicyEngine) -> None:
        self._inner = inner

    def evaluate(self, ctx: PipelineContext) -> PolicyDecision | BoundaryDenial:
        if ctx.principal is None:
            return BoundaryDenial(
                code="UNAUTHENTICATED",
                message="Policy requires authenticated principal",
                http_status=401,
                component="policy",
                details={"fail_closed": True},
            )
        decision = self._inner.evaluate(
            request_id=ctx.request_id,
            organization_id=ctx.principal.organization_id,
            agent_id=UUID(ctx.principal.agent_id),
            action_name=ctx.action_name,
        )
        ctx.meta["policy_source"] = "platform_policy_engine"
        # Map package enum → gateway enum (same values).
        return PolicyDecision(decision.value)


def map_engine_decision(d: EngineDecision) -> PolicyDecision:
    return PolicyDecision(d.value)
