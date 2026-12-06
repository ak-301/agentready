"""Bearer token authenticator — establishes VerifiedIdentity only."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from agentready_auth.crypto import looks_like_self_minted_jwt
from agentready_auth.models import AgentStatus, VerifiedIdentity
from agentready_auth.nonce import NonceReplayGuard
from agentready_auth.store import InMemoryAgentCredentialStore

if TYPE_CHECKING:
    pass


class AuthenticationError(Exception):
    def __init__(self, code: str, message: str, http_status: int = 401) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class BearerTokenAuthenticator:
    """
    AuthN only: verify platform-issued opaque bearer tokens.

    MUST NOT evaluate permissions, policy, consent, approval, or roles-as-authz.
    Tenant binding comes from the credential record — never from client claims.
    """

    def __init__(
        self,
        store: InMemoryAgentCredentialStore,
        *,
        nonce_guard: NonceReplayGuard | None = None,
        require_nonce: bool = True,
    ) -> None:
        self._store = store
        self._nonce_guard = nonce_guard or NonceReplayGuard()
        self._require_nonce = require_nonce

    def authenticate_bearer(
        self,
        *,
        authorization_header: str | None,
        nonce: str | None,
    ) -> VerifiedIdentity:
        if not authorization_header:
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Missing Authorization header",
            )
        scheme, _, token = authorization_header.partition(" ")
        if scheme.lower() != "bearer" or not token.strip():
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Authorization must be Bearer <platform-issued-token>",
            )
        token = token.strip()

        if looks_like_self_minted_jwt(token):
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Self-minted JWTs are not accepted; use platform-issued opaque tokens",
            )

        found = self._store.lookup_by_token(token)
        if found is None:
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Invalid or unknown credentials",
            )
        agent, cred = found

        if agent.status is not AgentStatus.ACTIVE:
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Agent identity is revoked",
            )
        if cred.revoked_at is not None:
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Credential has been revoked",
            )
        if cred.expires_at is not None and cred.expires_at <= _utcnow():
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Credential has expired",
            )
        # Defense: credential tenant must match agent tenant
        if cred.organization_id != agent.organization_id:
            raise AuthenticationError(
                "UNAUTHENTICATED",
                "Credential tenant binding is invalid",
                http_status=401,
            )

        if self._require_nonce:
            if not nonce or not nonce.strip():
                raise AuthenticationError(
                    "UNAUTHENTICATED",
                    "X-AR-Nonce header is required for replay protection",
                )
            ok = self._nonce_guard.check_and_remember(agent_id=agent.id, nonce=nonce)
            if not ok:
                raise AuthenticationError(
                    "REPLAY_DETECTED",
                    "Nonce was reused or invalid",
                )

        return VerifiedIdentity(
            agent_id=agent.id,
            organization_id=agent.organization_id,
            credential_id=cred.id,
            agent_name=agent.name,
        )
