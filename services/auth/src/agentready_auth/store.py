"""In-memory agent + credential store (Stage 9). Hash-only credentials."""

from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID, uuid4

from agentready_auth.crypto import generate_opaque_token, hash_token
from agentready_auth.models import (
    AgentRecord,
    AgentStatus,
    CredentialRecord,
    IssuedCredential,
)


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class InMemoryAgentCredentialStore:
    """
    Tenant-scoped agent identity store.

    Does NOT store permissions, roles-as-authz, consent, or approvals.
    """

    def __init__(self) -> None:
        self._agents: dict[UUID, AgentRecord] = {}
        self._credentials: dict[UUID, CredentialRecord] = {}
        # token_hash -> credential_id for O(1) auth lookup
        self._by_hash: dict[str, UUID] = {}

    def register_agent(
        self,
        *,
        organization_id: UUID,
        name: str,
        agent_id: UUID | None = None,
        operator_name: str | None = None,
    ) -> AgentRecord:
        aid = agent_id or uuid4()
        if aid in self._agents:
            raise ValueError("agent_id already registered")
        rec = AgentRecord(
            id=aid,
            organization_id=organization_id,
            name=name,
            status=AgentStatus.ACTIVE,
            created_at=_utcnow(),
            operator_name=operator_name,
        )
        self._agents[aid] = rec
        return rec

    def get_agent(self, agent_id: UUID) -> AgentRecord | None:
        return self._agents.get(agent_id)

    def revoke_agent(self, agent_id: UUID) -> None:
        agent = self._agents.get(agent_id)
        if agent is None:
            raise KeyError("unknown agent")
        agent.status = AgentStatus.REVOKED
        # Revoke all credentials for the agent.
        for cred in list(self._credentials.values()):
            if cred.agent_id == agent_id and cred.revoked_at is None:
                cred.revoked_at = _utcnow()

    def issue_credential(
        self,
        *,
        agent_id: UUID,
        label: str = "default",
        expires_at: datetime | None = None,
    ) -> IssuedCredential:
        agent = self._agents.get(agent_id)
        if agent is None:
            raise KeyError("unknown agent")
        if agent.status is not AgentStatus.ACTIVE:
            raise ValueError("cannot issue credential for revoked agent")
        token = generate_opaque_token()
        digest = hash_token(token)
        cid = uuid4()
        cred = CredentialRecord(
            id=cid,
            agent_id=agent_id,
            organization_id=agent.organization_id,
            token_hash=digest,
            label=label,
            created_at=_utcnow(),
            expires_at=expires_at,
            revoked_at=None,
        )
        self._credentials[cid] = cred
        self._by_hash[digest] = cid
        return IssuedCredential(
            agent_id=agent_id,
            organization_id=agent.organization_id,
            credential_id=cid,
            token=token,
            expires_at=expires_at,
            label=label,
        )

    def rotate_credential(
        self,
        *,
        credential_id: UUID,
        label: str | None = None,
        expires_at: datetime | None = None,
    ) -> IssuedCredential:
        old = self._credentials.get(credential_id)
        if old is None:
            raise KeyError("unknown credential")
        self.revoke_credential(credential_id)
        return self.issue_credential(
            agent_id=old.agent_id,
            label=label or f"rotated-from-{old.label}",
            expires_at=expires_at,
        )

    def revoke_credential(self, credential_id: UUID) -> None:
        cred = self._credentials.get(credential_id)
        if cred is None:
            raise KeyError("unknown credential")
        if cred.revoked_at is None:
            cred.revoked_at = _utcnow()
        self._by_hash.pop(cred.token_hash, None)

    def lookup_by_token(self, token: str) -> tuple[AgentRecord, CredentialRecord] | None:
        digest = hash_token(token)
        cid = self._by_hash.get(digest)
        if cid is None:
            return None
        cred = self._credentials.get(cid)
        if cred is None:
            return None
        agent = self._agents.get(cred.agent_id)
        if agent is None:
            return None
        return agent, cred
