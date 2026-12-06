"""Legacy Stage 8 demo gate — prefer GatewayApprovalService (Stage 11).

Kept for tests that inject an adapter-local auto-approve path.
Does not grant permissions or evaluate policy.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from agentready_gateway.domain.types import BoundaryDenial, PipelineContext

if TYPE_CHECKING:
    from agentready_action_engine.adapters.demo_business import DemoBusinessAdapter


class DemoApprovalGate:
    """
    Stage 8 bridge: when an action requires approval, require approval_id in params
    that exists on the demo adapter and is APPROVED (or allow PENDING→mark for tests).

    Prefer agentready_approval.GatewayApprovalService for production defaults.
    """

    def __init__(self, adapter: DemoBusinessAdapter, *, auto_approve: bool = False) -> None:
        self._adapter = adapter
        self._auto_approve = auto_approve

    def evaluate(self, ctx: PipelineContext) -> None | BoundaryDenial:
        if ctx.action is None or not ctx.action.requires_approval_boundary:
            return None
        # prepare_booking creates approval — do not require prior approval to run prepare.
        if ctx.action_name == "prepare_booking":
            ctx.approval_validated = False
            ctx.approval_id = None
            return None

        approval_id = None
        if isinstance(ctx.params, dict):
            approval_id = ctx.params.get("approval_id")
        if not approval_id or not isinstance(approval_id, str):
            return BoundaryDenial(
                code="APPROVAL_REQUIRED",
                message="approval_id is required for this action",
                http_status=403,
                component="approval",
                details={"fail_closed": True, "stage": 8},
            )

        appr = self._adapter.get_approval(ctx.business_id, approval_id)
        if appr is None:
            return BoundaryDenial(
                code="APPROVAL_INVALID",
                message="Unknown approval_id for tenant",
                http_status=400,
                component="approval",
                details={"fail_closed": True},
            )
        if self._auto_approve and appr["status"] == "PENDING":
            self._adapter.mark_approval_approved(ctx.business_id, approval_id)
            appr = self._adapter.get_approval(ctx.business_id, approval_id)
        if appr is None or appr["status"] not in ("APPROVED", "EXECUTED"):
            return BoundaryDenial(
                code="APPROVAL_REQUIRED",
                message="Approval has not been granted by a human approver",
                http_status=403,
                component="approval",
                details={"status": None if appr is None else appr["status"], "fail_closed": True},
            )
        ctx.approval_id = approval_id
        ctx.approval_validated = True
        return None
