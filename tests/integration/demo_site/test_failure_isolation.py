"""Failure isolation — human site must not require AgentReady."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.store import DemoDomainStore
from agentready_gateway.app import create_app
from agentready_gateway.boundaries.protocols import FailClosedAuthenticator
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry
from demo_business_site.app import create_human_site


def test_human_site_works_when_gateway_authn_fail_closed() -> None:
    org = uuid4()
    domain = DemoDomainStore()
    human = create_human_site(organization_id=org, domain=domain)
    human_client = TestClient(human)

    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    # Simulate broken / unavailable control-plane AuthN
    gw = create_app(
        build_container(
            Settings(),
            registry=reg,
            demo_domain=domain,
            authenticator=FailClosedAuthenticator(),
        )
    )
    gw_client = TestClient(gw)

    # Agent path denied
    denied = gw_client.post(f"/v1/businesses/{org}/actions/list_services", json={})
    assert denied.status_code == 501

    # Human site still books
    slot = human_client.get("/api/availability").json()["slots"][0]["slot_start"]
    book = human_client.post(
        "/book",
        data={
            "service_id": "svc_consult",
            "slot_start": slot,
            "party_name": "Isolated Human",
        },
        follow_redirects=False,
    )
    assert book.status_code == 303
    assert human_client.get("/healthz").json()["control_plane_required"] is False


def test_human_site_does_not_call_gateway_routes() -> None:
    """Static check: human app routes are not AAS /v1 paths."""
    app = create_human_site()
    paths = {getattr(r, "path", None) for r in app.routes}
    assert "/v1/businesses/{business_id}/actions/{action_name}" not in paths
    assert "/" in paths
    assert "/healthz" in paths
