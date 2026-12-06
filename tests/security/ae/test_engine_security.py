"""Security — Action Engine must not bypass control pipeline."""

from uuid import uuid4

from agentready_action_engine.adapters.demo_business import DemoBusinessAdapter
from agentready_action_engine.engine import ActionEngine
from agentready_action_engine.types import (
    AuthorizationContext,
    AuthorizedExecutionRequest,
    EngineDenial,
    PolicyDecisionName,
)
from fastapi.testclient import TestClient

from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry

from tests.unit.gateway.doubles import AllowAuthorizer, AllowPolicy, StaticAuthenticator


def test_engine_rejects_permission_smuggling_in_params() -> None:
    engine = ActionEngine(adapter=DemoBusinessAdapter())
    org = uuid4()
    outcome = engine.execute(
        AuthorizedExecutionRequest(
            request_id="r",
            correlation_id="c",
            organization_id=org,
            action_name="list_services",
            params={"permissions": ["*"]},
            auth=AuthorizationContext(
                agent_id="a",
                organization_id=org,
                authn_completed=True,
                authz_completed=True,
                policy_completed=True,
                policy_decision=PolicyDecisionName.ALLOW,
                approval_required=False,
                approval_validated=False,
            ),
            access_level=2,
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(outcome, EngineDenial)
    assert outcome.code == "FORBIDDEN_CLIENT_AUTHORITY"


def test_book_without_approval_denied_by_pipeline() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(),
        authenticator=StaticAuthenticator(org),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        registry=reg,
    )
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": "apr_forged",
                "service_id": "svc_consult",
                "slot_start": "t",
            }
        },
        headers={"Authorization": "Bearer test", "Idempotency-Key": "x"},
    )
    assert r.status_code == 400
    assert r.json()["error"]["details"]["component"] == "approval"
    assert r.json()["error"]["code"] == "APPROVAL_INVALID"


def test_default_runtime_still_fail_closed_at_authn() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(f"/v1/businesses/{org}/actions/list_services", json={})
    assert r.status_code == 401
    assert r.json()["error"]["details"]["component"] == "authn"
