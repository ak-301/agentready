"""Bridge ApprovalLifecycle audit hooks → gateway AuditWriter."""

from __future__ import annotations

from typing import Any

from agentready_approval.types import ApprovalRecord
from agentready_gateway.boundaries.protocols import AuditEvent, AuditWriter


def make_approval_audit_hook(audit: AuditWriter):
    def hook(event_type: str, record: ApprovalRecord, extra: dict[str, Any]) -> None:
        audit.write(
            AuditEvent(
                request_id=record.create_request_id or record.approval_id,
                correlation_id=record.approval_id,
                business_id=str(record.organization_id),
                action_name=record.requested_action,
                outcome=event_type,
                code=extra.get("code"),
                component="approval",
                organization_id=str(record.organization_id),
                extra={
                    "approval_id": record.approval_id,
                    "status": record.status.value,
                    "agent_id": record.agent_id,
                    "user_id": record.user_id,
                    "event_type": event_type,
                    **{k: v for k, v in extra.items() if k != "code"},
                },
            )
        )

    return hook
