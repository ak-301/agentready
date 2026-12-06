"""Fail-closed validation of upstream authorization context."""

from __future__ import annotations

from agentready_action_engine.types import (
    AuthorizationContext,
    AuthorizedExecutionRequest,
    EngineDenial,
    PolicyDecisionName,
)


def validate_authorization_context(
    req: AuthorizedExecutionRequest,
) -> EngineDenial | None:
    """Action Engine must not execute without complete upstream control proof."""

    auth = req.auth
    if req.organization_id != auth.organization_id:
        return EngineDenial(
            code="TENANT_MISMATCH",
            message="Execution tenant does not match authorization context",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True},
        )
    if not auth.authn_completed or not auth.agent_id:
        return EngineDenial(
            code="AUTHORIZATION_CONTEXT_INVALID",
            message="Authentication was not completed upstream",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True, "missing": "authn"},
        )
    if not auth.authz_completed:
        return EngineDenial(
            code="AUTHORIZATION_CONTEXT_INVALID",
            message="Authorization was not completed upstream",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True, "missing": "authz"},
        )
    if not auth.policy_completed:
        return EngineDenial(
            code="AUTHORIZATION_CONTEXT_INVALID",
            message="Policy evaluation was not completed upstream",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True, "missing": "policy"},
        )
    if auth.policy_decision is PolicyDecisionName.DENY:
        return EngineDenial(
            code="POLICY_DENIED",
            message="Action Engine refuses DENY policy decisions",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True},
        )
    if auth.policy_decision is PolicyDecisionName.REQUIRES_APPROVAL and not auth.approval_validated:
        return EngineDenial(
            code="APPROVAL_REQUIRED",
            message="Policy requires approval; Action Engine will not execute",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True},
        )
    if auth.approval_required and not auth.approval_validated:
        return EngineDenial(
            code="APPROVAL_REQUIRED",
            message="Approval boundary not satisfied; Action Engine will not execute",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True},
        )
    if auth.approval_validated and not auth.approval_id:
        return EngineDenial(
            code="APPROVAL_INVALID",
            message="approval_validated without approval_id",
            http_status=403,
            details={"component": "action_engine", "fail_closed": True},
        )
    # Engine never accepts client-shaped permission claims inside params.
    forbidden = {"policy", "permissions", "grants", "authorization", "approved", "principal"}
    bad = sorted(forbidden.intersection(req.params))
    if bad:
        return EngineDenial(
            code="FORBIDDEN_CLIENT_AUTHORITY",
            message="Execution params included authority-shaped fields",
            http_status=400,
            details={"rejected_keys": bad, "component": "action_engine"},
        )
    return None


def assert_context_is_not_policy_engine(auth: AuthorizationContext) -> None:
    """Documentation helper for tests — engine does not compute policy."""
    _ = auth
