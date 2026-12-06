"""In-memory approval store (Stage 11 — not durable Postgres)."""

from __future__ import annotations

from uuid import UUID

from agentready_approval.types import ApprovalRecord


class InMemoryApprovalStore:
    def __init__(self) -> None:
        self._by_id: dict[str, ApprovalRecord] = {}

    def put(self, record: ApprovalRecord) -> None:
        self._by_id[record.approval_id] = record

    def get(self, approval_id: str) -> ApprovalRecord | None:
        return self._by_id.get(approval_id)

    def get_for_org(self, organization_id: UUID, approval_id: str) -> ApprovalRecord | None:
        rec = self._by_id.get(approval_id)
        if rec is None or rec.organization_id != organization_id:
            return None
        return rec

    def all_for_org(self, organization_id: UUID) -> list[ApprovalRecord]:
        return [r for r in self._by_id.values() if r.organization_id == organization_id]
