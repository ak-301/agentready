"""Integration tests — HTTP routing for the gateway skeleton."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import (
    AllowApproval,
    AllowAuthorizer,
    AllowPolicy,
    StaticAuthenticator,
)


def test_healthz_independent_of_agent_pipeline() -> None:
    client = TestClient(create_app())
    r = client.get("/healthz")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["service"] == "agentready-gateway"


def test_action_route_default_fail_closed() -> None:
    org = uuid4()
    client = TestClient(create_app())
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={"X-Correlation-ID": "corr-http-1"},
    )
    assert r.status_code == 401
    data = r.json()
    assert data["error"]["code"] == "UNAUTHENTICATED"
    assert data["error"]["details"]["component"] == "authn"
    assert data["correlation_id"] == "corr-http-1"
    assert data["request_id"].startswith("req_")
    assert data["aas_version"] == "0.1"


def test_invalid_business_id() -> None:
    client = TestClient(create_app())
    r = client.post("/v1/businesses/not-a-uuid/actions/list_services", json={})
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "VALIDATION_FAILED"


def test_invalid_json_body() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        content=b"{not-json",
        headers={"Content-Type": "application/json"},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "VALIDATION_FAILED"


def test_client_authority_rejected_over_http() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={"policy": {"decision": "ALLOW"}},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_discovery_enters_pipeline() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.get(f"/v1/businesses/{org}/discovery")
    assert r.status_code == 401
    assert r.json()["error"]["details"]["component"] == "authn"


def test_discovery_and_capabilities_http_with_registry() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=reg,
    )
    client = TestClient(create_app(container))
    r = client.get(
        f"/v1/businesses/{org}/discovery",
        headers={"Authorization": "Bearer test"},
    )
    assert r.status_code == 200
    body = r.json()["result"]
    assert body["aas_version"] == "0.1"
    assert any(c["name"] == "booking" for c in body["capabilities"])

    r2 = client.get(
        f"/v1/businesses/{org}/capabilities",
        headers={"Authorization": "Bearer test"},
    )
    assert r2.status_code == 200
    caps = r2.json()["result"]["capabilities"]
    assert {c["name"] for c in caps} >= {"discovery", "services", "availability", "booking"}
