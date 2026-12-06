"""Integration — registry isolation across tenants via gateway."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import AllowApproval, AllowAuthorizer, AllowPolicy, StaticAuthenticator


def test_cannot_read_other_tenant_discovery() -> None:
    org_a = uuid4()
    org_b = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org_a)
    # Authenticated as A but request path B
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org_a),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=reg,
    )
    client = TestClient(create_app(container))
    r = client.get(
        f"/v1/businesses/{org_b}/discovery",
        headers={"Authorization": "Bearer test"},
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "TENANT_MISMATCH"
