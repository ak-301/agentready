"""Integration — gateway + action engine read/prepare/book path."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_gateway.domain.types import PolicyDecision
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import AllowAuthorizer, AllowPolicy, StaticAuthenticator


def test_http_read_prepare_book_demo_workflow() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(PolicyDecision.ALLOW),
        registry=reg,
    )
    # Override policy to ALLOW so book path focuses on Approval Service
    # (default policy is REQUIRES_APPROVAL; Approval Service still required).
    client = TestClient(create_app(container))
    headers = {"Authorization": "Bearer test"}

    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=headers,
    )
    assert r.status_code == 200
    assert r.json()["result"]["services"]

    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=headers,
    )
    assert avail.status_code == 200
    slot = avail.json()["result"]["slots"][0]["slot_start"]

    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=headers,
    )
    assert prep.status_code == 200
    approval_id = prep.json()["result"]["approval_id"]

    assert container.approval_lifecycle is not None
    container.approval_lifecycle.approve(
        organization_id=org,
        approval_id=approval_id,
        decided_by_user_id="demo_approver",
    )

    book = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "idem-http-1"},
    )
    assert book.status_code == 200
    assert book.json()["result"]["booking_id"]

    replay = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers={**headers, "Idempotency-Key": "idem-http-1"},
    )
    assert replay.status_code == 200
    assert replay.json()["meta"].get("idempotent_replay") is True
