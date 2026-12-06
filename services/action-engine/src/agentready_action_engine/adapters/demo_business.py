"""Demo-business adapter — Action Engine boundary to the demo domain SoR.

Implements BusinessAdapter. Does not authorize. Does not serve human HTML.
When ApprovalLifecycle is injected, prepare/book use the platform Approval Service.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import TYPE_CHECKING, Any
from uuid import UUID, uuid4

from agentready_demo_domain.errors import DomainError
from agentready_demo_domain.store import DemoDomainStore

if TYPE_CHECKING:
    from agentready_approval.service import ApprovalLifecycle


class AdapterError(Exception):
    def __init__(self, code: str, message: str, http_status: int = 400) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status


def _map_domain(exc: DomainError) -> AdapterError:
    return AdapterError(exc.code, exc.message, exc.http_status)


class DemoBusinessAdapter:
    """Maps AAS actions to the shared demo domain store (agent path only)."""

    def __init__(
        self,
        approval_lifecycle: ApprovalLifecycle | None = None,
        *,
        domain: DemoDomainStore | None = None,
    ) -> None:
        self._domain = domain or DemoDomainStore()
        self._approvals = approval_lifecycle

    @property
    def domain(self) -> DemoDomainStore:
        return self._domain

    def ensure_seeded(self, organization_id: UUID) -> None:
        self._domain.ensure_seeded(organization_id)

    def invoke(
        self,
        *,
        organization_id: UUID,
        action_name: str,
        params: dict[str, Any],
        approval_id: str | None,
        agent_id: str | None = None,
        request_id: str | None = None,
    ) -> dict[str, Any]:
        self.ensure_seeded(organization_id)
        try:
            if action_name == "list_services":
                return {"services": self._domain.list_services(organization_id)}
            if action_name == "search_services":
                return {
                    "services": self._domain.search_services(
                        organization_id, str(params.get("query", ""))
                    )
                }
            if action_name == "get_service":
                return {"service": self._domain.get_service(organization_id, params["service_id"])}
            if action_name == "check_availability":
                return {
                    "slots": self._domain.check_availability(
                        organization_id, params["service_id"]
                    )
                }
            if action_name == "prepare_booking":
                return self._prepare_booking(
                    organization_id=organization_id,
                    params=params,
                    agent_id=agent_id,
                    request_id=request_id,
                )
            if action_name == "book_appointment":
                return self._book_appointment(
                    organization_id=organization_id,
                    params=params,
                    approval_id=approval_id,
                    request_id=request_id,
                )
        except DomainError as exc:
            raise _map_domain(exc) from exc

        raise AdapterError(
            "ACTION_NOT_SUPPORTED",
            f"Demo adapter does not support action '{action_name}'",
            501,
        )

    def _prepare_booking(
        self,
        *,
        organization_id: UUID,
        params: dict[str, Any],
        agent_id: str | None,
        request_id: str | None,
    ) -> dict[str, Any]:
        if self._approvals is not None:
            from agentready_approval.types import ApprovalError

            user_id = "demo_approver"
            party = params.get("party")
            if isinstance(party, dict) and party.get("user_id"):
                user_id = str(party["user_id"])
            elif isinstance(party, str) and party:
                user_id = party
            try:
                rec = self._approvals.create_pending(
                    organization_id=organization_id,
                    agent_id=agent_id or "unknown_agent",
                    user_id=user_id,
                    requested_action="book_appointment",
                    params=params,
                    request_id=request_id,
                    risk_level="medium",
                )
            except ApprovalError as exc:
                raise AdapterError(exc.code, exc.message, exc.http_status) from exc
            self._domain.put_approval_mirror(
                organization_id,
                {
                    "approval_id": rec.approval_id,
                    "status": rec.status.value,
                    "service_id": params["service_id"],
                    "slot_start": params["slot_start"],
                    "party": params.get("party"),
                    "expires_at": rec.expires_at.isoformat(),
                    "organization_id": str(organization_id),
                    "platform_owned": True,
                },
            )
            return {
                "approval_id": rec.approval_id,
                "expires_at": rec.expires_at.isoformat(),
                "status": rec.status.value,
            }

        aid = f"apr_{uuid4().hex[:12]}"
        expires = datetime.now(timezone.utc) + timedelta(hours=1)
        self._domain.put_approval_mirror(
            organization_id,
            {
                "approval_id": aid,
                "status": "PENDING",
                "service_id": params["service_id"],
                "slot_start": params["slot_start"],
                "party": params.get("party"),
                "expires_at": expires.isoformat(),
                "organization_id": str(organization_id),
                "platform_owned": False,
            },
        )
        return {
            "approval_id": aid,
            "expires_at": expires.isoformat(),
            "status": "PENDING",
        }

    def _book_appointment(
        self,
        *,
        organization_id: UUID,
        params: dict[str, Any],
        approval_id: str | None,
        request_id: str | None,
    ) -> dict[str, Any]:
        aid = approval_id or params.get("approval_id")
        if not aid:
            raise AdapterError("APPROVAL_INVALID", "Unknown or missing approval_id", 400)

        if self._approvals is not None:
            platform = self._approvals.get(organization_id, str(aid))
            if platform is None:
                raise AdapterError("APPROVAL_INVALID", "Unknown or missing approval_id", 400)
            if platform.status.value == "EXECUTED":
                raise AdapterError(
                    "APPROVAL_REPLAY",
                    "Approval already executed; replay denied",
                    409,
                )
            if platform.status.value != "APPROVED":
                raise AdapterError(
                    "APPROVAL_REQUIRED",
                    f"Approval status {platform.status.value}",
                    403,
                )
            try:
                booking = self._domain.commit_agent_booking(
                    organization_id,
                    approval_id=str(aid),
                    service_id=params["service_id"],
                    slot_start=params["slot_start"],
                )
            except DomainError as exc:
                raise _map_domain(exc) from exc
            from agentready_approval.types import ApprovalError

            try:
                self._approvals.mark_executed(
                    organization_id=organization_id,
                    approval_id=str(aid),
                    request_id=request_id,
                )
            except ApprovalError as exc:
                raise AdapterError(exc.code, exc.message, exc.http_status) from exc
            return {"booking_id": booking["booking_id"], "status": "confirmed"}

        mirror = self._domain.get_approval_mirror(organization_id, str(aid))
        if mirror is None:
            raise AdapterError("APPROVAL_INVALID", "Unknown or missing approval_id", 400)
        if mirror["status"] == "EXECUTED" and mirror.get("booking_id"):
            existing = self._domain.get_booking(organization_id, mirror["booking_id"])
            return {"booking_id": existing["booking_id"], "status": "confirmed"}
        if mirror["status"] not in ("PENDING", "APPROVED", "EXECUTED"):
            raise AdapterError("APPROVAL_INVALID", f"Approval status {mirror['status']}", 400)
        if params.get("service_id") != mirror["service_id"] or params.get("slot_start") != mirror[
            "slot_start"
        ]:
            raise AdapterError(
                "APPROVAL_DIGEST_MISMATCH",
                "Booking params do not match approved prepare",
                400,
            )
        try:
            booking = self._domain.commit_agent_booking(
                organization_id,
                approval_id=str(aid),
                service_id=params["service_id"],
                slot_start=params["slot_start"],
            )
        except DomainError as exc:
            raise _map_domain(exc) from exc
        return {"booking_id": booking["booking_id"], "status": "confirmed"}

    def mark_approval_approved(self, organization_id: UUID, approval_id: str) -> None:
        """Test/helper: simulate human approval outside the Action Engine."""
        self.ensure_seeded(organization_id)
        if self._approvals is not None:
            from agentready_approval.types import ApprovalError

            try:
                self._approvals.approve(
                    organization_id=organization_id,
                    approval_id=approval_id,
                    decided_by_user_id="demo_approver",
                )
            except ApprovalError as exc:
                raise AdapterError(exc.code, exc.message, exc.http_status) from exc
            mirror = self._domain.get_approval_mirror(organization_id, approval_id)
            if mirror is not None:
                mirror["status"] = "APPROVED"
            return
        appr = self._domain.get_approval_mirror(organization_id, approval_id)
        if appr is None:
            raise AdapterError("APPROVAL_INVALID", "Unknown approval_id", 404)
        if appr["status"] == "PENDING":
            appr["status"] = "APPROVED"

    def get_approval(self, organization_id: UUID, approval_id: str) -> dict[str, Any] | None:
        if self._approvals is not None:
            rec = self._approvals.get(organization_id, approval_id)
            if rec is None:
                return None
            return {
                "approval_id": rec.approval_id,
                "status": rec.status.value,
                "expires_at": rec.expires_at.isoformat(),
                "requested_action": rec.requested_action,
                "parameter_digest": rec.parameter_digest,
                "params": dict(rec.params),
            }
        return self._domain.get_approval_mirror(organization_id, approval_id)
