"""Idempotency store for Level 4 EXECUTE (in-memory Stage 8)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any
from uuid import UUID

from agentready_action_engine.types import EngineDenial, EngineResult


def payload_digest(params: dict[str, Any]) -> str:
    canonical = json.dumps(params, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(slots=True)
class _Record:
    digest: str
    result: EngineResult


class InMemoryIdempotencyStore:
    """Per (organization_id, action_name, key). Not durable."""

    def __init__(self) -> None:
        self._records: dict[tuple[str, str, str], _Record] = {}

    def check_or_conflict(
        self,
        *,
        organization_id: UUID,
        action_name: str,
        key: str,
        params: dict[str, Any],
    ) -> EngineResult | EngineDenial | None:
        digest = payload_digest(params)
        slot = (str(organization_id), action_name, key)
        existing = self._records.get(slot)
        if existing is None:
            return None
        if existing.digest != digest:
            return EngineDenial(
                code="IDEMPOTENCY_KEY_CONFLICT",
                message="Idempotency-Key reused with a different payload",
                http_status=409,
                details={"component": "action_engine"},
            )
        replay = EngineResult(
            payload=dict(existing.result.payload),
            side_effect_committed=existing.result.side_effect_committed,
            idempotent_replay=True,
        )
        return replay

    def remember(
        self,
        *,
        organization_id: UUID,
        action_name: str,
        key: str,
        params: dict[str, Any],
        result: EngineResult,
    ) -> None:
        slot = (str(organization_id), action_name, key)
        self._records[slot] = _Record(digest=payload_digest(params), result=result)
