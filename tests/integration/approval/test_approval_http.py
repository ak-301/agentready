"""Integration — prepare → human approve → book via Approval Service."""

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
    assert container.credential_store and container.grant_store and container.approval_lifecycle
    agent = container.credential_store.register_agent(organization_id=org, name="apr")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.grant_mvp_profile(organization_id=org, agent_id=agent.id)
    client = TestClient(create_app(container))
    return org, client, issued, container, agent


def test_book_without_approval_is_denied() -> None:
    org, client, issued, container, _ = _provisioned()
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": "apr_missing",
                "service_id": "svc_consult",
                "slot_start": "t",
            }
        },
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
            "Idempotency-Key": "idem-deny",
        },
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "APPROVAL_INVALID"
    assert r.json()["policy"]["decision"] == "REQUIRES_APPROVAL"
    assert container.decision_log is not None
    kinds = {rec.kind for rec in container.decision_log.records}
    assert "authz" in kinds and "policy" in kinds


def test_prepare_approve_book_and_audit() -> None:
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
    assert prep.json()["result"]["status"] == "PENDING"

    # Human approval (lifecycle API — UX channel TBD)
    assert container.approval_lifecycle is not None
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
        headers={**headers, "Idempotency-Key": "idem-apr-1"},
    )
    assert book.status_code == 200
    assert book.json()["result"]["booking_id"]

    # Decision log includes approval decisions; audit has approval events
    assert container.decision_log is not None
    apr_codes = {
        r.code for r in container.decision_log.records if r.kind == "approval"
    }
    assert "APPROVAL_CREATED" in apr_codes
    assert "APPROVAL_GRANTED" in apr_codes
    assert "APPROVAL_VALIDATED" in apr_codes or "APPROVAL_EXECUTED" in apr_codes

    approval_audit = [e for e in container.audit.events if e.component == "approval"]
    assert any(e.outcome == "approval.created" for e in approval_audit)
    assert any(e.outcome == "approval.approved" for e in approval_audit)
    assert any(e.outcome == "approval.executed" for e in approval_audit)

    # Idempotent replay
    headers["X-AR-Nonce"] = str(uuid4())
    replay = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "idem-apr-1"},
    )
    assert replay.status_code == 200
    assert replay.json()["meta"].get("idempotent_replay") is True


def test_reject_then_book_denied() -> None:
    org, client, issued, container, _ = _provisioned()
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
    container.approval_lifecycle.reject(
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
        headers={**headers, "Idempotency-Key": "idem-rej"},
    )
    assert book.status_code == 403
    assert book.json()["error"]["code"] == "APPROVAL_REQUIRED"
