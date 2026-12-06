"""Unit tests — pipeline fail-closed boundaries and ordering."""

from uuid import uuid4

from agentready_gateway.boundaries.protocols import (
    ConfigurableRateLimiter,
    FailClosedApprovalService,
    FailClosedAuthorizer,
    FailClosedPolicyEngine,
)
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_gateway.domain.types import PolicyDecision
from agentready_registry.service import InMemoryCapabilityRegistry

from .doubles import (
    AllowApproval,
    AllowAuthorizer,
    AllowPolicy,
    StaticAuthenticator,
    StubExecution,
)

ORG = uuid4()


def _provisioned_registry() -> InMemoryCapabilityRegistry:
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(ORG)
    return reg


def test_default_pipeline_fails_closed_at_authn() -> None:
    c = build_container(Settings(rate_limit_enforced=False))
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={},
        body={},
        correlation_header="corr_test",
    )
    assert outcome.http_status == 401
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "UNAUTHENTICATED"
    assert outcome.envelope.error.details["component"] == "authn"
    assert outcome.envelope.correlation_id == "corr_test"
    assert len(c.audit.events) == 1
    assert c.audit.events[0].outcome == "denied"


def test_fails_closed_at_authz_after_authn() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=FailClosedAuthorizer(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 501
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.details["component"] == "authz"


def test_fails_closed_at_policy() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=FailClosedPolicyEngine(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.details["component"] == "policy"


def test_unknown_action_after_security_boundaries() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="delete_everything",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 404
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "ACTION_NOT_FOUND"


def test_unprovisioned_org_fail_closed() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        registry=InMemoryCapabilityRegistry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 404
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "ORGANIZATION_NOT_PROVISIONED"


def test_approval_required_actions_fail_closed_at_approval() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=FailClosedApprovalService(),
        execution=StubExecution(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="book_appointment",
        headers={"authorization": "Bearer test"},
        body={"params": {"slot": "x"}},
        correlation_header=None,
    )
    assert outcome.http_status == 501
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.details["component"] == "approval"


def test_non_discovery_action_executes_via_action_engine() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 200
    assert outcome.envelope.result is not None
    assert "services" in outcome.envelope.result
    assert outcome.ctx.authz_completed is True
    assert outcome.ctx.policy_completed is True


def test_book_without_validated_approval_denied() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),  # does not set approval_validated
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="book_appointment",
        headers={"authorization": "Bearer test", "idempotency-key": "k"},
        body={
            "params": {
                "approval_id": "apr_x",
                "service_id": "svc_consult",
                "slot_start": "t",
            }
        },
        correlation_header=None,
    )
    assert outcome.http_status == 403
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "APPROVAL_REQUIRED"


def test_tenant_mismatch_denied() -> None:
    other = uuid4()
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(other),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 403
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "TENANT_MISMATCH"


def test_happy_path_with_explicit_test_doubles_only() -> None:
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(PolicyDecision.ALLOW),
        approval_service=AllowApproval(),
        execution=StubExecution({"services": []}),
        registry=_provisioned_registry(),
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={"authorization": "Bearer test"},
        body={},
        correlation_header="corr_ok",
    )
    assert outcome.http_status == 200
    assert outcome.envelope.error is None
    assert outcome.envelope.result == {"services": []}
    assert outcome.envelope.policy.decision == "ALLOW"
    assert c.audit.events[-1].outcome == "success"


def test_discovery_via_registry_handoff() -> None:
    reg = _provisioned_registry()
    c = build_container(
        Settings(),
        authenticator=StaticAuthenticator(ORG),
        authorizer=AllowAuthorizer(),
        policy_engine=AllowPolicy(),
        approval_service=AllowApproval(),
        registry=reg,
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="get_discovery",
        headers={"authorization": "Bearer test"},
        body=None,
        correlation_header=None,
    )
    assert outcome.http_status == 200
    assert outcome.envelope.result is not None
    assert outcome.envelope.result["provisioned"] is True
    names = {c["name"] for c in outcome.envelope.result["capabilities"]}
    assert "services" in names
    assert "booking" in names
    assert any(n["code"] == "REGISTRY_DOES_NOT_AUTHORIZE" for n in outcome.envelope.result["notices"])
    assert outcome.ctx.meta.get("resolution_source") == "capability_registry"


def test_rate_limit_enforced() -> None:
    limiter = ConfigurableRateLimiter(per_minute=1, enforced=True)
    c = build_container(
        Settings(rate_limit_enforced=True, rate_limit_per_minute=1),
        rate_limiter=limiter,
    )
    c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={},
        body={},
        correlation_header=None,
    )
    outcome = c.pipeline.run(
        business_id=ORG,
        action_name="list_services",
        headers={},
        body={},
        correlation_header=None,
    )
    assert outcome.http_status == 429
    assert outcome.envelope.error is not None
    assert outcome.envelope.error.code == "RATE_LIMITED"
