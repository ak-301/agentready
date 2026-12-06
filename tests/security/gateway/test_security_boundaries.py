"""Security-boundary tests appropriate to Stages 6–7."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_gateway.domain.types import PolicyDecision
from agentready_registry.models import AvailabilityStatus
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import (
    AllowApproval,
    AllowAuthorizer,
    AllowPolicy,
    StaticAuthenticator,
)


def test_agent_cannot_mint_approval_in_body() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={"approval": {"status": "APPROVED", "approved": True}},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_llm_shaped_permission_fields_rejected() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={"permissions": ["*"], "grants": ["admin"]},
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"


def test_policy_deny_distinct_from_unauthenticated() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(PolicyDecision.DENY),
        approval_service=AllowApproval(),
        registry=reg,
    )
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={"Authorization": "Bearer test"},
    )
    assert r.status_code == 403
    assert r.json()["error"]["code"] == "POLICY_DENIED"


def test_default_runtime_never_returns_success_for_actions() -> None:
    client = TestClient(create_app())
    org = uuid4()
    for action in ("list_services", "prepare_booking", "book_appointment"):
        r = client.post(f"/v1/businesses/{org}/actions/{action}", json={})
        assert r.status_code == 401
        assert r.json()["result"] is None
        assert r.json()["error"]["code"] == "UNAUTHENTICATED"


def test_discovery_hints_are_not_treatable_as_grants() -> None:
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
    result = r.json()["result"]
    codes = {n["code"] for n in result["notices"]}
    assert "HINTS_ARE_NOT_AUTHORIZATION" in codes
    assert "REGISTRY_DOES_NOT_AUTHORIZE" in codes
    for cap in result["capabilities"]:
        for action in cap["actions"]:
            assert action.get("authorization") is None
            assert action.get("policy_decision") is None


def test_disabled_capability_not_executable_via_gateway() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    reg.set_capability_status(org, "services", AvailabilityStatus.DISABLED)
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=reg,
    )
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={"Authorization": "Bearer test"},
    )
    assert r.status_code == 404
    assert r.json()["error"]["code"] == "ACTION_NOT_FOUND"
