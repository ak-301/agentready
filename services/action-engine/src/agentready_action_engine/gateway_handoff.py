"""Gateway ExecutionHandoff wrapping ActionEngine (no AuthZ inside)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from agentready_action_engine.types import (
    AuthorizationContext,
    AuthorizedExecutionRequest,
    EngineDenial,
    EngineResult,
    PolicyDecisionName,
)
from agentready_gateway.boundaries.protocols import ExecutionResult
from agentready_gateway.domain.types import BoundaryDenial, PipelineContext, PolicyDecision

if TYPE_CHECKING:
    from agentready_action_engine.engine import ActionEngine
    from agentready_registry.service import CapabilityRegistry


class ActionEngineHandoff:
    """Maps gateway PipelineContext → ActionEngine after upstream boundaries."""

    def __init__(self, engine: ActionEngine, registry: CapabilityRegistry) -> None:
        self._engine = engine
        self._registry = registry

    def execute(self, ctx: PipelineContext) -> ExecutionResult | BoundaryDenial:
        if ctx.principal is None or ctx.action is None or ctx.policy_decision is None:
            return BoundaryDenial(
                code="AUTHORIZATION_CONTEXT_INVALID",
                message="Missing upstream principal/action/policy for Action Engine",
                http_status=403,
                component="action_engine",
                details={"fail_closed": True},
            )
        if not ctx.authn_completed or not ctx.authz_completed or not ctx.policy_completed:
            return BoundaryDenial(
                code="AUTHORIZATION_CONTEXT_INVALID",
                message="Upstream control pipeline flags incomplete",
                http_status=403,
                component="action_engine",
                details={
                    "fail_closed": True,
                    "authn_completed": ctx.authn_completed,
                    "authz_completed": ctx.authz_completed,
                    "policy_completed": ctx.policy_completed,
                },
            )

        action_def = self._registry.resolve_action(
            ctx.business_id, ctx.action_name or "", require_enabled=True
        )
        if action_def is None:
            return BoundaryDenial(
                code="ACTION_NOT_FOUND",
                message=f"Unknown or disabled action '{ctx.action_name}'",
                http_status=404,
                component="capability_registry",
            )

        approval_required = bool(ctx.action.requires_approval_boundary)
        auth = AuthorizationContext(
            agent_id=ctx.principal.agent_id,
            organization_id=ctx.principal.organization_id,
            authn_completed=ctx.authn_completed,
            authz_completed=ctx.authz_completed,
            policy_completed=ctx.policy_completed,
            policy_decision=PolicyDecisionName(ctx.policy_decision.value),
            approval_required=approval_required,
            approval_validated=ctx.approval_validated,
            approval_id=ctx.approval_id,
        )
        req = AuthorizedExecutionRequest(
            request_id=ctx.request_id,
            correlation_id=ctx.correlation_id,
            organization_id=ctx.business_id,
            action_name=ctx.action_name or "",
            params=dict(ctx.params),
            auth=auth,
            idempotency_key=ctx.idempotency_key,
            access_level=int(ctx.action.access_level),
            input_schema=dict(action_def.input_schema),
            output_schema=dict(action_def.output_schema),
            capability_name=action_def.capability_name,
        )
        outcome = self._engine.execute(req)
        if isinstance(outcome, EngineDenial):
            return BoundaryDenial(
                code=outcome.code,
                message=outcome.message,
                http_status=outcome.http_status,
                retryable=outcome.retryable,
                component="action_engine",
                details=dict(outcome.details),
            )
        assert isinstance(outcome, EngineResult)
        if outcome.idempotent_replay:
            ctx.meta["idempotent_replay"] = True
        return ExecutionResult(
            payload=outcome.payload,
            side_effect_committed=outcome.side_effect_committed,
        )
