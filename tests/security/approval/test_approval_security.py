"""Security — Approval Service rejects forgery and substitution."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry


def _auth_client():
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    agent = container.credential_store.register_agent(organization_id=org, name="sec")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.grant_mvp_profile(organization_id=org, agent_id=agent.id)
    return org, TestClient(create_app(container)), issued, container, agent


def test_client_minted_approval_status_rejected() -> None:
    org, client, issued, _, _ = _auth_client()
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "approval": {"status": "APPROVED"},
            "params": {
                "approval_id": "apr_forged",
                "service_id": "svc_consult",
                "slot_start": "t",
            },
        },
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
            "Idempotency-Key": "s1",
        },
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_param_substitution_after_approve_denied() -> None:
    org, client, issued, container, _ = _auth_client()
    headers = {
        "Authorization": f"Bearer {issued.token}",
        "X-AR-Nonce": str(uuid4()),
    }
    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    other = avail.json()["result"]["slots"][1]["slot_start"]
    headers["X-AR-Nonce"] = str(uuid4())
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    approval_id = prep.json()["result"]["approval_id"]
    container.approval_lifecycle.approve(
        organization_id=org,
        approval_id=approval_id,
        decided_by_user_id="demo_approver",
    )
    headers["X-AR-Nonce"] = str(uuid4())
    book = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": other,
            }
        },
        headers={**headers, "Idempotency-Key": "s2"},
    )
    assert book.status_code == 400
    assert book.json()["error"]["code"] == "APPROVAL_DIGEST_MISMATCH"


def test_pending_without_human_approve_denied() -> None:
    org, client, issued, _, _ = _auth_client()
    headers = {
        "Authorization": f"Bearer {issued.token}",
        "X-AR-Nonce": str(uuid4()),
    }
    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    headers["X-AR-Nonce"] = str(uuid4())
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    approval_id = prep.json()["result"]["approval_id"]
    headers["X-AR-Nonce"] = str(uuid4())
    book = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "s3"},
    )
    assert book.status_code == 403
    assert book.json()["error"]["code"] == "APPROVAL_REQUIRED"
