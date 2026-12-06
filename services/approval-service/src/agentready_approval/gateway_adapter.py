"""Gateway ApprovalService adapter — evaluate binding at EXECUTE time."""

from __future__ import annotations

from agentready_approval.service import ApprovalLifecycle
from agentready_approval.types import ApprovalError
from agentready_gateway.domain.types import BoundaryDenial, PipelineContext


class GatewayApprovalService:
    """
    Implements gateway ApprovalService protocol.

    Does not authenticate, authorize grants, or evaluate policy.
    Skips prepare_booking (creates approval material later in Action Engine path).
    """

    def __init__(self, lifecycle: ApprovalLifecycle) -> None:
        self._lifecycle = lifecycle

    @property
    def lifecycle(self) -> ApprovalLifecycle:
        return self._lifecycle

    def evaluate(self, ctx: PipelineContext) -> None | BoundaryDenial:
        if ctx.action is None:
            return BoundaryDenial(
                code="APPROVAL_REQUIRED",
                message="Action required before approval evaluation",
                http_status=403,
                component="approval",
                details={"fail_closed": True, "stage": 11},
            )
        # prepare creates approval — do not require prior approval.
        if ctx.action_name == "prepare_booking" or not ctx.action.requires_approval_boundary:
            ctx.approval_validated = False
            ctx.approval_id = None
            return None

        if ctx.principal is None:
            return BoundaryDenial(
                code="UNAUTHENTICATED",
                message="Approval validation requires authenticated principal",
                http_status=401,
                component="approval",
                details={"fail_closed": True},
            )

        approval_id = None
        if isinstance(ctx.params, dict):
            raw = ctx.params.get("approval_id")
            if isinstance(raw, str):
                approval_id = raw
        if not approval_id:
            return BoundaryDenial(
                code="APPROVAL_REQUIRED",
                message="approval_id is required for this action",
                http_status=403,
                component="approval",
                details={"fail_closed": True, "stage": 11},
            )

        try:
            self._lifecycle.validate_for_execute(
                organization_id=ctx.business_id,
                agent_id=ctx.principal.agent_id,
                approval_id=approval_id,
                requested_action=ctx.action_name or "",
                params=dict(ctx.params) if isinstance(ctx.params, dict) else {},
                request_id=ctx.request_id,
            )
        except ApprovalError as exc:
            return BoundaryDenial(
                code=exc.code,
                message=exc.message,
                http_status=exc.http_status,
                component="approval",
                details={**exc.details, "fail_closed": True, "stage": 11},
            )

        ctx.approval_id = approval_id
        ctx.approval_validated = True
        ctx.meta["approval"] = {"validated": True, "approval_id": approval_id}
        return None
