"""Decision audit log for AuthZ and Policy (every decision recorded)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import UUID


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(slots=True)
class DecisionRecord:
    kind: str  # authz | policy
    request_id: str
    organization_id: str
    agent_id: str | None
    action_name: str | None
    outcome: str
    code: str | None = None
    details: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=_utcnow)


class DecisionLog:
    """In-memory decision log. Not durable. Not a substitute for AuditWriter."""

    def __init__(self) -> None:
        self.records: list[DecisionRecord] = []

    def record(self, record: DecisionRecord) -> None:
        self.records.append(record)

    def for_request(self, request_id: str) -> list[DecisionRecord]:
        return [r for r in self.records if r.request_id == request_id]
