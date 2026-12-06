"""Integration — AuthN + AuthZ + Policy through gateway."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry

def _provisioned():
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store is not None
    assert container.grant_store is not None
    agent = container.credential_store.register_agent(organization_id=org, name="pol")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.grant_mvp_profile(organization_id=org, agent_id=agent.id)
    client = TestClient(create_app(container))
    return org, client, issued, container, agent


def test_granted_read_allow_executes() -> None:
    org, client, issued, _, _ = _provisioned()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 200
    assert r.json()["policy"]["decision"] == "ALLOW"
    assert r.json()["result"]["services"]


def test_book_requires_approval_path() -> None:
    org, client, issued, container, agent = _provisioned()
    # Without human approval: policy REQUIRES_APPROVAL → Approval Service denies
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": "apr_x",
                "service_id": "svc_consult",
                "slot_start": "t",
            }
        },
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
            "Idempotency-Key": "idem-1",
        },
    )
    assert r.status_code == 400
    assert r.json()["error"]["details"]["component"] == "approval"
    assert r.json()["policy"]["decision"] == "REQUIRES_APPROVAL"

    # Decision log has authz + policy
    assert container.decision_log is not None
    kinds = {rec.kind for rec in container.decision_log.records}
    assert "authz" in kinds and "policy" in kinds


def test_prepare_then_book_with_approval_gate() -> None:
    org, client, issued, container, agent = _provisioned()
    headers = {
        "Authorization": f"Bearer {issued.token}",
        "X-AR-Nonce": str(uuid4()),
    }
    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    assert avail.status_code == 200
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    headers["X-AR-Nonce"] = str(uuid4())
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    assert prep.status_code == 200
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
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "idem-full"},
    )
    assert book.status_code == 200
    assert book.json()["result"]["booking_id"]
