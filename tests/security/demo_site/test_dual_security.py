"""Security — dual interface boundaries."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair


def test_human_booking_does_not_bypass_agent_approval_requirement() -> None:
    """Agent still needs approval even if human site exists."""
    pair = provision_demo_pair(organization_id=uuid4())
    agent = TestClient(pair.gateway_app)
    org = pair.organization_id
    headers = {
        "Authorization": f"Bearer {pair.agent_token}",
        "X-AR-Nonce": str(uuid4()),
    }
    avail = agent.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    headers["X-AR-Nonce"] = str(uuid4())
    prep = agent.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    approval_id = prep.json()["result"]["approval_id"]
    headers["X-AR-Nonce"] = str(uuid4())
    book = agent.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "sec-1"},
    )
    assert book.status_code == 403
    assert book.json()["error"]["code"] == "APPROVAL_REQUIRED"


def test_slot_taken_by_human_blocks_agent_commit() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    human = TestClient(pair.human_app)
    agent = TestClient(pair.gateway_app)
    org = pair.organization_id
    headers = {
        "Authorization": f"Bearer {pair.agent_token}",
        "X-AR-Nonce": str(uuid4()),
    }
    avail = agent.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    # Human books the slot first
    human.post(
        "/book",
        data={
            "service_id": "svc_consult",
            "slot_start": slot,
            "party_name": "Walk-in",
        },
        follow_redirects=False,
    )
    headers["X-AR-Nonce"] = str(uuid4())
    prep = agent.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    approval_id = prep.json()["result"]["approval_id"]
    pair.container.approval_lifecycle.approve(
        organization_id=org,
        approval_id=approval_id,
        decided_by_user_id="demo_approver",
    )
    headers["X-AR-Nonce"] = str(uuid4())
    book = agent.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "sec-2"},
    )
    assert book.status_code == 409
    assert book.json()["error"]["code"] == "SLOT_UNAVAILABLE"
