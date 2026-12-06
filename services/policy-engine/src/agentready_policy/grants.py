"""Authorization grants — what an agent is allowed to request. Not policy outcome."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4


class GrantEffect(str, Enum):
    ALLOW = "allow"
    DENY = "deny"


@dataclass(slots=True)
class PermissionGrant:
    id: UUID
    organization_id: UUID
    agent_id: UUID
    action_name: str
    effect: GrantEffect
    created_at: datetime


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class InMemoryGrantStore:
    """
    Tenant-scoped permission grants (Volume 07 `permissions` shape).

    AuthZ only: presence of allow grant. Does NOT return ALLOW/DENY/REQUIRES_APPROVAL policy.
    """

    def __init__(self) -> None:
        # (org, agent, action) -> PermissionGrant
        self._grants: dict[tuple[str, str, str], PermissionGrant] = {}

    def upsert(
        self,
        *,
        organization_id: UUID,
        agent_id: UUID,
        action_name: str,
        effect: GrantEffect = GrantEffect.ALLOW,
    ) -> PermissionGrant:
        key = (str(organization_id), str(agent_id), action_name)
        grant = PermissionGrant(
            id=uuid4(),
            organization_id=organization_id,
            agent_id=agent_id,
            action_name=action_name,
            effect=effect,
            created_at=_utcnow(),
        )
        self._grants[key] = grant
        return grant

    def revoke(self, *, organization_id: UUID, agent_id: UUID, action_name: str) -> None:
        self._grants.pop((str(organization_id), str(agent_id), action_name), None)

    def get(
        self,
        *,
        organization_id: UUID,
        agent_id: UUID,
        action_name: str,
    ) -> PermissionGrant | None:
        return self._grants.get((str(organization_id), str(agent_id), action_name))

    def grant_mvp_profile(self, *, organization_id: UUID, agent_id: UUID) -> None:
        """Grant AAS MVP actions (except high-risk). AuthZ only — policy still applies."""
        actions = (
            "get_discovery",
            "list_capabilities",
            "list_services",
            "search_services",
            "get_service",
            "check_availability",
            "prepare_booking",
            "book_appointment",
        )
        for name in actions:
            self.upsert(
                organization_id=organization_id,
                agent_id=agent_id,
                action_name=name,
                effect=GrantEffect.ALLOW,
            )
