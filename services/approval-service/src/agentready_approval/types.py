"""Approval domain types."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import UUID


class ApprovalStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"
    CANCELLED = "CANCELLED"
    EXECUTED = "EXECUTED"
    FAILED = "FAILED"


TERMINAL_BEFORE_EXECUTE = frozenset(
    {
        ApprovalStatus.REJECTED,
        ApprovalStatus.EXPIRED,
        ApprovalStatus.CANCELLED,
        ApprovalStatus.FAILED,
    }
)


@dataclass(slots=True)
class ApprovalRecord:
    approval_id: str
    organization_id: UUID
    agent_id: str
    user_id: str
    requested_action: str
    parameter_digest: str
    params: dict[str, Any]
    status: ApprovalStatus
    created_at: datetime
    expires_at: datetime
    risk_level: str = "medium"
    requested_resource: str | None = None
    decision_at: datetime | None = None
    decided_by_user_id: str | None = None
    decision_reason: str | None = None
    create_request_id: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


class ApprovalError(Exception):
    def __init__(
        self,
        code: str,
        message: str,
        *,
        http_status: int = 400,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status
        self.details = details or {}
