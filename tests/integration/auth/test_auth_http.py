"""Integration — AuthN with gateway; AuthZ still fail-closed."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import AllowAuthorizer, AllowPolicy, AllowApproval


def test_valid_token_reaches_authz_boundary() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store is not None
    agent = container.credential_store.register_agent(organization_id=org, name="integ")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    # AuthN passed; AuthZ denies without grants (Stage 10)
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "PERMISSION_DENIED"
    assert r.json()["error"]["details"]["component"] == "authz"


def test_authn_success_does_not_authorize_execution() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=reg,
    )
    assert container.credential_store is not None
    agent = container.credential_store.register_agent(organization_id=org, name="integ2")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 200
    assert r.json()["result"]["services"] is not None
