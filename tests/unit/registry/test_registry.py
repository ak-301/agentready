"""Unit tests — Capability Registry."""

from uuid import uuid4

import pytest

from agentready_registry.models import AvailabilityStatus
from agentready_registry.profiles import MVP_PROFILE_ID
from agentready_registry.service import InMemoryCapabilityRegistry, TenantIsolationError


def test_provision_mvp_is_generic_not_salon_registry() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    state = reg.get_organization_state(org)
    assert state.provisioned is True
    assert state.aas_profile == MVP_PROFILE_ID
    names = {c.name for c in reg.list_capabilities(org)}
    assert names == {"availability", "booking", "discovery", "services"}
    assert "salon" not in names


def test_discovery_includes_schemas_permissions_risk_version() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    doc = reg.build_discovery_document(org)
    booking = next(c for c in doc["capabilities"] if c["name"] == "booking")
    book = next(a for a in booking["actions"] if a["name"] == "book_appointment")
    assert book["access_level"] == 4
    assert book["risk_level"] == "high"
    assert "booking:execute" in book["required_permissions"]
    assert book["input_schema"]["type"] == "object"
    assert book["output_schema"]["type"] == "object"
    assert book["interface_version"] == "0.1"
    assert book["default_policy_hint"] == "requires_approval"
    assert book["authorization"] is None
    assert book["policy_decision"] is None


def test_disabled_capability_hides_actions_from_resolution_and_discovery() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    reg.set_capability_status(org, "booking", AvailabilityStatus.DISABLED)
    assert reg.resolve_action(org, "book_appointment") is None
    doc = reg.build_discovery_document(org)
    booking = next(c for c in doc["capabilities"] if c["name"] == "booking")
    assert booking["enabled"] is False
    assert booking["actions"] == []


def test_tenant_isolation_no_cross_org_leak() -> None:
    org_a = uuid4()
    org_b = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org_a)
    assert reg.resolve_action(org_b, "list_services") is None
    assert reg.list_capabilities(org_b) == ()
    doc_b = reg.build_discovery_document(org_b)
    assert doc_b["provisioned"] is False
    assert doc_b["capabilities"] == []


def test_registry_does_not_expose_authz_api() -> None:
    reg = InMemoryCapabilityRegistry()
    assert not hasattr(reg, "authorize")
    assert not hasattr(reg, "evaluate_policy")
    assert not hasattr(reg, "approve")
    assert not hasattr(reg, "execute")


def test_action_org_mismatch_rejected_on_register() -> None:
    from agentready_registry.models import (
        AccessLevel,
        ActionDefinition,
        CapabilityDefinition,
        PolicyHint,
        RiskLevel,
    )

    org = uuid4()
    other = uuid4()
    bad_action = ActionDefinition(
        name="x",
        capability_name="services",
        description="x",
        access_level=AccessLevel.READ,
        risk_level=RiskLevel.LOW,
        required_permissions=("services:read",),
        input_schema={"type": "object"},
        output_schema={"type": "object"},
        interface_version="0.1",
        status=AvailabilityStatus.ENABLED,
        default_policy_hint=PolicyHint.ALLOW,
        requires_approval_boundary=False,
        organization_id=other,
    )
    cap = CapabilityDefinition(
        name="services",
        description="s",
        interface_version="0.1",
        status=AvailabilityStatus.ENABLED,
        organization_id=org,
        actions=(bad_action,),
    )
    reg = InMemoryCapabilityRegistry()
    with pytest.raises(TenantIsolationError):
        reg.register_capability(cap)
