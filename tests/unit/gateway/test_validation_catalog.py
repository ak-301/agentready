"""Unit tests — validation and catalog."""

from uuid import uuid4

from agentready_gateway.domain.catalog import known_action_names, resolve_action
from agentready_gateway.domain.types import PipelineContext
from agentready_gateway.http.validation import validate_and_sanitize_body


def test_catalog_is_capability_generic_not_salon_specific() -> None:
    names = known_action_names()
    assert "list_services" in names
    assert "list_capabilities" in names
    assert "book_appointment" in names
    assert "get_discovery" in names
    # No salon-hardcoded action names
    assert not any("salon" in n for n in names)
    action = resolve_action("book_appointment")
    assert action is not None
    assert action.capability == "booking"
    assert action.requires_approval_boundary is True


def test_rejects_client_policy_smuggling() -> None:
    ctx = PipelineContext(
        request_id="r",
        correlation_id="c",
        business_id=uuid4(),
        action_name="list_services",
        raw_headers={},
        raw_body=None,
    )
    err = validate_and_sanitize_body(ctx, {"policy": {"decision": "ALLOW"}, "params": {}})
    assert err is not None
    assert err.code == "FORBIDDEN_CLIENT_AUTHORITY"


def test_rejects_body_organization_id_claim() -> None:
    ctx = PipelineContext(
        request_id="r",
        correlation_id="c",
        business_id=uuid4(),
        action_name="list_services",
        raw_headers={},
        raw_body=None,
    )
    err = validate_and_sanitize_body(ctx, {"organization_id": str(uuid4())})
    assert err is not None
    assert err.code == "FORBIDDEN_CLIENT_AUTHORITY"


def test_accepts_clean_params() -> None:
    ctx = PipelineContext(
        request_id="r",
        correlation_id="c",
        business_id=uuid4(),
        action_name="check_availability",
        raw_headers={},
        raw_body=None,
    )
    err = validate_and_sanitize_body(ctx, {"params": {"service_id": "svc_1"}})
    assert err is None
    assert ctx.params["service_id"] == "svc_1"
