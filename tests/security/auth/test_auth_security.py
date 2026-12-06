"""Security — AuthN negative paths and claim rejection."""

from datetime import datetime, timedelta, timezone
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry


def _issued_client(org):
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store is not None
    agent = container.credential_store.register_agent(organization_id=org, name="sec")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    client = TestClient(create_app(container))
    return client, issued, container


def test_forged_jwt_rejected() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": (
                "Bearer eyJhbGciOiJub25lIn0."
                "eyJhZ2VudF9pZCI6ImZvcmdlIiwicGVybWlzc2lvbnMiOlsiKiJdfQ.x"
            ),
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 401
    assert r.json()["error"]["code"] == "UNAUTHENTICATED"


def test_body_identity_claims_rejected_before_authn_effect() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={"agent_id": str(uuid4()), "organization_id": str(org), "role": "admin"},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_tenant_mismatch_after_verified_identity() -> None:
    org_a = uuid4()
    org_b = uuid4()
    client, issued, _ = _issued_client(org_a)
    r = client.post(
        f"/v1/businesses/{org_b}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "TENANT_MISMATCH"


def test_expired_token_http() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store is not None
    agent = container.credential_store.register_agent(organization_id=org, name="exp")
    issued = container.credential_store.issue_credential(
        agent_id=agent.id,
        expires_at=datetime.now(timezone.utc) - timedelta(seconds=5),
    )
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 401
    assert "expired" in r.json()["error"]["message"].lower()


def test_nonce_replay_http() -> None:
    org = uuid4()
    client, issued, _ = _issued_client(org)
    nonce = str(uuid4())
    headers = {
        "Authorization": f"Bearer {issued.token}",
        "X-AR-Nonce": nonce,
    }
    r1 = client.post(f"/v1/businesses/{org}/actions/list_services", json={}, headers=headers)
    assert r1.status_code == 403  # no grants → AuthZ deny after authn
    r2 = client.post(f"/v1/businesses/{org}/actions/list_services", json={}, headers=headers)
    assert r2.status_code == 401
    assert r2.json()["error"]["code"] == "REPLAY_DETECTED"


def test_authn_does_not_imply_execute_rights() -> None:
    """Valid identity still blocked at AuthZ — AuthN ≠ AuthZ."""
    org = uuid4()
    client, issued, _ = _issued_client(org)
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": "x",
                "service_id": "svc_consult",
                "slot_start": "t",
            }
        },
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
            "Idempotency-Key": "k",
        },
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "PERMISSION_DENIED"
    assert r.json()["error"]["details"]["component"] == "authz"
