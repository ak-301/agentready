"""Dual interface — human site + agent control path share domain SoR."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair


def test_agent_full_control_path_with_shared_domain() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    human = TestClient(pair.human_app)
    agent = TestClient(pair.gateway_app)
    org = pair.organization_id
    headers = {
        "Authorization": f"Bearer {pair.agent_token}",
        "X-AR-Nonce": str(uuid4()),
    }

    # 1 Human visits normally
    assert human.get("/").status_code == 200
    assert "Cedar" in human.get("/").text

    # 2 Agent discovers capabilities
    caps = agent.get(f"/v1/businesses/{org}/capabilities", headers=headers)
    assert caps.status_code == 200
    assert caps.json()["result"]

    headers["X-AR-Nonce"] = str(uuid4())
    disc = agent.get(f"/v1/businesses/{org}/discovery", headers=headers)
    assert disc.status_code == 200

    # 3 Services + availability
    headers["X-AR-Nonce"] = str(uuid4())
    services = agent.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=headers,
    )
    assert services.status_code == 200
    assert services.json()["result"]["services"]

    headers["X-AR-Nonce"] = str(uuid4())
    avail = agent.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    assert avail.status_code == 200
    slot = avail.json()["result"]["slots"][0]["slot_start"]

    # 4 Prepare
    headers["X-AR-Nonce"] = str(uuid4())
    prep = agent.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    assert prep.status_code == 200
    approval_id = prep.json()["result"]["approval_id"]

    # 5 Policy requires approval (visible on book attempt before approve)
    headers["X-AR-Nonce"] = str(uuid4())
    denied = agent.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "dual-deny"},
    )
    assert denied.status_code == 403
    assert denied.json()["policy"]["decision"] == "REQUIRES_APPROVAL"

    # 6–7 Human approves + digest-bound execute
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
        headers={**headers, "Idempotency-Key": "dual-book"},
    )
    assert book.status_code == 200
    booking_id = book.json()["result"]["booking_id"]

    # 8–9 Audit + shared SoR visible on human site API
    assert any(e.outcome == "success" for e in pair.container.audit.events)
    assert any(e.component == "approval" for e in pair.container.audit.events)
    human_bookings = human.get("/api/bookings").json()["bookings"]
    assert any(b["booking_id"] == booking_id for b in human_bookings)

    # 10 High-risk / unauthorized denied
    headers["X-AR-Nonce"] = str(uuid4())
    pay = agent.post(
        f"/v1/businesses/{org}/actions/payment_charge",
        json={"params": {}},
        headers=headers,
    )
    assert pay.status_code in (403, 404, 501)
    # Prefer policy deny when action known to policy defaults
    if pay.status_code == 403:
        assert pay.json()["error"]["code"] in {
            "POLICY_DENIED",
            "PERMISSION_DENIED",
            "ACTION_NOT_FOUND",
        }

    # Idempotent replay
    headers["X-AR-Nonce"] = str(uuid4())
    replay = agent.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "dual-book"},
    )
    assert replay.status_code == 200
    assert replay.json()["meta"].get("idempotent_replay") is True


def test_tenant_isolation_on_human_and_agent() -> None:
    a = provision_demo_pair(organization_id=uuid4())
    b = provision_demo_pair(organization_id=uuid4())
    human_a = TestClient(a.human_app)
    slot = human_a.get("/api/availability").json()["slots"][0]["slot_start"]
    human_a.post(
        "/book",
        data={
            "service_id": "svc_consult",
            "slot_start": slot,
            "party_name": "Tenant A",
        },
        follow_redirects=False,
    )
    # Tenant B still has original availability count
    human_b = TestClient(b.human_app)
    assert len(human_b.get("/api/availability").json()["slots"]) == 3
    assert len(human_a.get("/api/availability").json()["slots"]) == 2
