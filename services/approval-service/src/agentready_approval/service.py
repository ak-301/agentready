"""Approval lifecycle — create / decide / expire / validate / execute.

Not AuthN, AuthZ, or Policy. Not an LLM. Platform-issued only.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Callable
from uuid import UUID, uuid4

from agentready_approval.digest import bound_params, parameter_digest
from agentready_approval.store import InMemoryApprovalStore
from agentready_approval.types import ApprovalError, ApprovalRecord, ApprovalStatus
from agentready_policy.logging import DecisionLog, DecisionRecord

AuditHook = Callable[[str, ApprovalRecord, dict[str, Any]], None]

DEFAULT_TTL = timedelta(hours=1)


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class ApprovalLifecycle:
    """Owns approval state transitions for transactional actions."""

    def __init__(
        self,
        store: InMemoryApprovalStore | None = None,
        *,
        decision_log: DecisionLog | None = None,
        audit_hook: AuditHook | None = None,
        default_ttl: timedelta = DEFAULT_TTL,
    ) -> None:
        self._store = store or InMemoryApprovalStore()
        self._log = decision_log
        self._audit = audit_hook
        self._default_ttl = default_ttl

    @property
    def store(self) -> InMemoryApprovalStore:
        return self._store

    def create_pending(
        self,
        *,
        organization_id: UUID,
        agent_id: str,
        user_id: str,
        requested_action: str,
        params: dict[str, Any],
        request_id: str | None = None,
        risk_level: str = "medium",
        requested_resource: str | None = None,
        ttl: timedelta | None = None,
    ) -> ApprovalRecord:
        now = _utcnow()
        expires = now + (ttl or self._default_ttl)
        aid = f"apr_{uuid4().hex[:16]}"
        digest = parameter_digest(requested_action, params)
        record = ApprovalRecord(
            approval_id=aid,
            organization_id=organization_id,
            agent_id=agent_id,
            user_id=user_id,
            requested_action=requested_action,
            parameter_digest=digest,
            params=bound_params(requested_action, params),
            status=ApprovalStatus.PENDING,
            created_at=now,
            expires_at=expires,
            risk_level=risk_level,
            requested_resource=requested_resource,
            create_request_id=request_id,
        )
        self._store.put(record)
        self._record_decision(
            request_id=request_id or aid,
            record=record,
            outcome="PENDING",
            code="APPROVAL_CREATED",
        )
        self._emit_audit("approval.created", record, {"code": "APPROVAL_CREATED"})
        return record

    def get(self, organization_id: UUID, approval_id: str) -> ApprovalRecord | None:
        rec = self._store.get_for_org(organization_id, approval_id)
        if rec is None:
            return None
        return self._apply_expiry(rec)

    def approve(
        self,
        *,
        organization_id: UUID,
        approval_id: str,
        decided_by_user_id: str,
        reason: str | None = None,
        request_id: str | None = None,
    ) -> ApprovalRecord:
        rec = self._require(organization_id, approval_id)
        rec = self._apply_expiry(rec)
        if rec.status is not ApprovalStatus.PENDING:
            raise ApprovalError(
                "APPROVAL_INVALID",
                f"Cannot approve approval in status {rec.status.value}",
                http_status=409,
                details={"status": rec.status.value},
            )
        rec.status = ApprovalStatus.APPROVED
        rec.decision_at = _utcnow()
        rec.decided_by_user_id = decided_by_user_id
        rec.decision_reason = reason
        self._store.put(rec)
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="APPROVED",
            code="APPROVAL_GRANTED",
        )
        self._emit_audit("approval.approved", rec, {"code": "APPROVAL_GRANTED"})
        return rec

    def reject(
        self,
        *,
        organization_id: UUID,
        approval_id: str,
        decided_by_user_id: str,
        reason: str | None = None,
        request_id: str | None = None,
    ) -> ApprovalRecord:
        rec = self._require(organization_id, approval_id)
        rec = self._apply_expiry(rec)
        if rec.status is not ApprovalStatus.PENDING:
            raise ApprovalError(
                "APPROVAL_INVALID",
                f"Cannot reject approval in status {rec.status.value}",
                http_status=409,
                details={"status": rec.status.value},
            )
        rec.status = ApprovalStatus.REJECTED
        rec.decision_at = _utcnow()
        rec.decided_by_user_id = decided_by_user_id
        rec.decision_reason = reason
        self._store.put(rec)
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="REJECTED",
            code="APPROVAL_REJECTED",
        )
        self._emit_audit("approval.rejected", rec, {"code": "APPROVAL_REJECTED"})
        return rec

    def cancel(
        self,
        *,
        organization_id: UUID,
        approval_id: str,
        decided_by_user_id: str | None = None,
        reason: str | None = None,
        request_id: str | None = None,
    ) -> ApprovalRecord:
        rec = self._require(organization_id, approval_id)
        rec = self._apply_expiry(rec)
        if rec.status not in (ApprovalStatus.PENDING, ApprovalStatus.APPROVED):
            raise ApprovalError(
                "APPROVAL_INVALID",
                f"Cannot cancel approval in status {rec.status.value}",
                http_status=409,
                details={"status": rec.status.value},
            )
        rec.status = ApprovalStatus.CANCELLED
        rec.decision_at = _utcnow()
        rec.decided_by_user_id = decided_by_user_id
        rec.decision_reason = reason
        self._store.put(rec)
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="CANCELLED",
            code="APPROVAL_CANCELLED",
        )
        self._emit_audit("approval.cancelled", rec, {"code": "APPROVAL_CANCELLED"})
        return rec

    def validate_for_execute(
        self,
        *,
        organization_id: UUID,
        agent_id: str,
        approval_id: str,
        requested_action: str,
        params: dict[str, Any],
        request_id: str | None = None,
    ) -> ApprovalRecord:
        """Re-validate binding at EXECUTE time. Never trusts client status claims."""
        rec = self._store.get_for_org(organization_id, approval_id)
        if rec is None:
            raise ApprovalError(
                "APPROVAL_INVALID",
                "Unknown approval_id for tenant",
                http_status=400,
                details={"fail_closed": True},
            )
        rec = self._apply_expiry(rec)
        if rec.status is ApprovalStatus.EXPIRED:
            self._record_decision(
                request_id=request_id or approval_id,
                record=rec,
                outcome="DENIED",
                code="APPROVAL_EXPIRED",
            )
            raise ApprovalError(
                "APPROVAL_EXPIRED",
                "Approval has expired",
                http_status=403,
                details={"status": "EXPIRED", "fail_closed": True},
            )
        if rec.status is ApprovalStatus.EXECUTED:
            # ADR-026: allow through so Action Engine can serve same-key idempotent
            # replays. Fresh executes with a new Idempotency-Key must fail in the
            # adapter with APPROVAL_REPLAY.
            self._record_decision(
                request_id=request_id or approval_id,
                record=rec,
                outcome="VALIDATED",
                code="APPROVAL_ALREADY_EXECUTED",
            )
            return rec
        if rec.status is not ApprovalStatus.APPROVED:
            self._record_decision(
                request_id=request_id or approval_id,
                record=rec,
                outcome="DENIED",
                code="APPROVAL_REQUIRED",
                details={"status": rec.status.value},
            )
            raise ApprovalError(
                "APPROVAL_REQUIRED",
                "Approval has not been granted by a human approver",
                http_status=403,
                details={"status": rec.status.value, "fail_closed": True},
            )
        if rec.agent_id != agent_id:
            raise ApprovalError(
                "APPROVAL_BINDING_MISMATCH",
                "Approval agent binding does not match requester",
                http_status=403,
                details={"fail_closed": True},
            )
        if rec.requested_action != requested_action:
            raise ApprovalError(
                "APPROVAL_BINDING_MISMATCH",
                "Approval action binding does not match request",
                http_status=403,
                details={"fail_closed": True},
            )
        digest = parameter_digest(requested_action, params)
        if digest != rec.parameter_digest:
            self._record_decision(
                request_id=request_id or approval_id,
                record=rec,
                outcome="DENIED",
                code="APPROVAL_DIGEST_MISMATCH",
            )
            raise ApprovalError(
                "APPROVAL_DIGEST_MISMATCH",
                "Booking params do not match approved prepare",
                http_status=400,
                details={"fail_closed": True},
            )
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="VALIDATED",
            code="APPROVAL_VALIDATED",
        )
        return rec

    def mark_executed(
        self,
        *,
        organization_id: UUID,
        approval_id: str,
        request_id: str | None = None,
    ) -> ApprovalRecord:
        rec = self._require(organization_id, approval_id)
        if rec.status is ApprovalStatus.EXECUTED:
            return rec
        if rec.status is not ApprovalStatus.APPROVED:
            raise ApprovalError(
                "APPROVAL_INVALID",
                f"Cannot mark executed from status {rec.status.value}",
                http_status=409,
                details={"status": rec.status.value},
            )
        rec.status = ApprovalStatus.EXECUTED
        self._store.put(rec)
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="EXECUTED",
            code="APPROVAL_EXECUTED",
        )
        self._emit_audit("approval.executed", rec, {"code": "APPROVAL_EXECUTED"})
        return rec

    def mark_failed(
        self,
        *,
        organization_id: UUID,
        approval_id: str,
        reason: str | None = None,
        request_id: str | None = None,
    ) -> ApprovalRecord:
        rec = self._require(organization_id, approval_id)
        if rec.status not in (ApprovalStatus.APPROVED, ApprovalStatus.PENDING):
            raise ApprovalError(
                "APPROVAL_INVALID",
                f"Cannot mark failed from status {rec.status.value}",
                http_status=409,
            )
        rec.status = ApprovalStatus.FAILED
        rec.decision_reason = reason
        self._store.put(rec)
        self._record_decision(
            request_id=request_id or approval_id,
            record=rec,
            outcome="FAILED",
            code="APPROVAL_FAILED",
        )
        self._emit_audit("approval.failed", rec, {"code": "APPROVAL_FAILED"})
        return rec

    def _require(self, organization_id: UUID, approval_id: str) -> ApprovalRecord:
        rec = self._store.get_for_org(organization_id, approval_id)
        if rec is None:
            raise ApprovalError(
                "APPROVAL_INVALID",
                "Unknown approval_id for tenant",
                http_status=404,
            )
        return rec

    def _apply_expiry(self, rec: ApprovalRecord) -> ApprovalRecord:
        if rec.status in (
            ApprovalStatus.PENDING,
            ApprovalStatus.APPROVED,
        ) and _utcnow() >= rec.expires_at:
            rec.status = ApprovalStatus.EXPIRED
            self._store.put(rec)
            self._emit_audit("approval.expired", rec, {"code": "APPROVAL_EXPIRED"})
        return rec

    def _record_decision(
        self,
        *,
        request_id: str,
        record: ApprovalRecord,
        outcome: str,
        code: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        if self._log is None:
            return
        self._log.record(
            DecisionRecord(
                kind="approval",
                request_id=request_id,
                organization_id=str(record.organization_id),
                agent_id=record.agent_id,
                action_name=record.requested_action,
                outcome=outcome,
                code=code,
                details={
                    "approval_id": record.approval_id,
                    "status": record.status.value,
                    **(details or {}),
                },
            )
        )

    def _emit_audit(self, event_type: str, record: ApprovalRecord, extra: dict[str, Any]) -> None:
        if self._audit is None:
            return
        self._audit(event_type, record, extra)
