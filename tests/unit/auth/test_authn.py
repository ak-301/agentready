"""Unit tests — Authentication (identity only)."""

from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from agentready_auth.authenticator import AuthenticationError, BearerTokenAuthenticator
from agentready_auth.crypto import hash_token, looks_like_self_minted_jwt
from agentready_auth.nonce import NonceReplayGuard
from agentready_auth.store import InMemoryAgentCredentialStore


def test_issue_stores_hash_not_plaintext() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="demo-agent")
    issued = store.issue_credential(agent_id=agent.id, label="t1")
    assert issued.token.startswith("ar_agt_")
    assert hash_token(issued.token) in store._by_hash  # noqa: SLF001
    # plaintext never in credential records
    for cred in store._credentials.values():  # noqa: SLF001
        assert issued.token not in cred.token_hash
        assert not cred.token_hash.startswith("ar_agt_")


def test_authenticate_success() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    issued = store.issue_credential(agent_id=agent.id)
    authn = BearerTokenAuthenticator(store, require_nonce=True)
    identity = authn.authenticate_bearer(
        authorization_header=f"Bearer {issued.token}",
        nonce=str(uuid4()),
    )
    assert identity.agent_id == agent.id
    assert identity.organization_id == org


def test_missing_authorization() -> None:
    authn = BearerTokenAuthenticator(InMemoryAgentCredentialStore())
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(authorization_header=None, nonce="n1")
    assert ei.value.code == "UNAUTHENTICATED"


def test_invalid_token() -> None:
    authn = BearerTokenAuthenticator(InMemoryAgentCredentialStore())
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(
            authorization_header="Bearer ar_agt_notreal",
            nonce=str(uuid4()),
        )
    assert ei.value.code == "UNAUTHENTICATED"


def test_expired_credential() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    past = datetime.now(timezone.utc) - timedelta(minutes=1)
    issued = store.issue_credential(agent_id=agent.id, expires_at=past)
    authn = BearerTokenAuthenticator(store)
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(
            authorization_header=f"Bearer {issued.token}",
            nonce=str(uuid4()),
        )
    assert "expired" in ei.value.message.lower()


def test_revoked_credential() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    issued = store.issue_credential(agent_id=agent.id)
    store.revoke_credential(issued.credential_id)
    authn = BearerTokenAuthenticator(store)
    with pytest.raises(AuthenticationError):
        authn.authenticate_bearer(
            authorization_header=f"Bearer {issued.token}",
            nonce=str(uuid4()),
        )


def test_revoked_agent() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    issued = store.issue_credential(agent_id=agent.id)
    store.revoke_agent(agent.id)
    authn = BearerTokenAuthenticator(store)
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(
            authorization_header=f"Bearer {issued.token}",
            nonce=str(uuid4()),
        )
    assert "revoked" in ei.value.message.lower()


def test_rotation_revokes_old_token() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    old = store.issue_credential(agent_id=agent.id, label="old")
    new = store.rotate_credential(credential_id=old.credential_id)
    authn = BearerTokenAuthenticator(store)
    with pytest.raises(AuthenticationError):
        authn.authenticate_bearer(
            authorization_header=f"Bearer {old.token}",
            nonce=str(uuid4()),
        )
    identity = authn.authenticate_bearer(
        authorization_header=f"Bearer {new.token}",
        nonce=str(uuid4()),
    )
    assert identity.credential_id == new.credential_id


def test_nonce_replay_rejected() -> None:
    store = InMemoryAgentCredentialStore()
    org = uuid4()
    agent = store.register_agent(organization_id=org, name="a1")
    issued = store.issue_credential(agent_id=agent.id)
    guard = NonceReplayGuard(ttl_seconds=600)
    authn = BearerTokenAuthenticator(store, nonce_guard=guard, require_nonce=True)
    nonce = str(uuid4())
    authn.authenticate_bearer(
        authorization_header=f"Bearer {issued.token}",
        nonce=nonce,
    )
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(
            authorization_header=f"Bearer {issued.token}",
            nonce=nonce,
        )
    assert ei.value.code == "REPLAY_DETECTED"


def test_rejects_self_minted_jwt() -> None:
    assert looks_like_self_minted_jwt(
        "eyJhbGciOiJub25lIn0.eyJhZ2VudF9pZCI6ImZvcmdlIn0.sig"
    )
    store = InMemoryAgentCredentialStore()
    authn = BearerTokenAuthenticator(store)
    with pytest.raises(AuthenticationError) as ei:
        authn.authenticate_bearer(
            authorization_header=(
                "Bearer eyJhbGciOiJub25lIn0.eyJhZ2VudF9pZCI6ImZvcmdlIiwib3JnIjoieCJ9.sig"
            ),
            nonce=str(uuid4()),
        )
    assert "Self-minted" in ei.value.message


def test_authenticator_has_no_authz_api() -> None:
    authn = BearerTokenAuthenticator(InMemoryAgentCredentialStore())
    assert not hasattr(authn, "authorize")
    assert not hasattr(authn, "evaluate_policy")
    assert not hasattr(authn, "grant")
