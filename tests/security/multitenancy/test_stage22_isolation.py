"""Stage 22 — explicit cross-tenant denial suite."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair


def test_agent_token_cannot_read_other_tenant_discovery() -> None:
    a = provision_demo_pair(organization_id=uuid4())
    b = provision_demo_pair(organization_id=uuid4())
    client = TestClient(a.gateway_app)
    r = client.get(
        f"/v1/businesses/{b.organization_id}/discovery",
        headers={"Authorization": f"Bearer {a.agent_token}", "X-AR-Nonce": str(uuid4())},
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "TENANT_MISMATCH"


def test_approval_store_partitioned_by_org() -> None:
    a = provision_demo_pair(organization_id=uuid4())
    b = provision_demo_pair(organization_id=uuid4())
    ca = TestClient(a.gateway_app)
    # prepare on A
    slot = ca.post(
        f"/v1/businesses/{a.organization_id}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers={"Authorization": f"Bearer {a.agent_token}", "X-AR-Nonce": str(uuid4())},
    ).json()["result"]["slots"][0]["slot_start"]
    prep = ca.post(
        f"/v1/businesses/{a.organization_id}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers={"Authorization": f"Bearer {a.agent_token}", "X-AR-Nonce": str(uuid4())},
    )
    aid = prep.json()["result"]["approval_id"]
    assert a.container.approval_lifecycle.get(a.organization_id, aid) is not None
    assert b.container.approval_lifecycle.get(b.organization_id, aid) is None
