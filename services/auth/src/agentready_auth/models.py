"""AuthN domain models. No permission/grant fields — identity only."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from uuid import UUID


class AgentStatus(str, Enum):
    ACTIVE = "active"
    REVOKED = "revoked"


@dataclass(slots=True)
class AgentRecord:
    id: UUID
    organization_id: UUID
    name: str
    status: AgentStatus
    created_at: datetime
    operator_name: str | None = None


@dataclass(slots=True)
class CredentialRecord:
    id: UUID
    agent_id: UUID
    organization_id: UUID
    token_hash: str
    label: str
    created_at: datetime
    expires_at: datetime | None = None
    revoked_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class IssuedCredential:
    """Returned once at issuance/rotation. Plaintext token is never stored."""

    agent_id: UUID
    organization_id: UUID
    credential_id: UUID
    token: str
    expires_at: datetime | None
    label: str


@dataclass(frozen=True, slots=True)
class VerifiedIdentity:
    """Independently verified identity — not a permission grant."""

    agent_id: UUID
    organization_id: UUID
    credential_id: UUID
    agent_name: str
