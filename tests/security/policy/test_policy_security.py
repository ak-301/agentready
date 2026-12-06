"""Security — AuthZ/Policy cannot be client-controlled; AuthN ≠ AuthZ ≠ Policy."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_policy.engine import InMemoryPolicyRuleStore
from agentready_policy.types import PolicyDecision
from agentready_registry.service import InMemoryCapabilityRegistry


def test_client_policy_claim_rejected() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={"policy": {"decision": "ALLOW"}, "permissions": ["*"]},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_no_grant_cannot_bypass_with_token() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store
    agent = container.credential_store.register_agent(organization_id=org, name="nog")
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
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "PERMISSION_DENIED"


def test_policy_override_denies_even_with_grant() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    rules = InMemoryPolicyRuleStore()
    rules.add(
        organization_id=org,
        action_name="list_services",
        decision=PolicyDecision.DENY,
        priority=999,
    )
    container = build_container(Settings(), registry=reg, policy_rules=rules)
    assert container.credential_store and container.grant_store
    agent = container.credential_store.register_agent(organization_id=org, name="deny")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.grant_mvp_profile(organization_id=org, agent_id=agent.id)
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={
            "Authorization": f"Bearer {issued.token}",
            "X-AR-Nonce": str(uuid4()),
        },
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "POLICY_DENIED"
