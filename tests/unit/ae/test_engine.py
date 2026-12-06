"""Unit tests — Action Engine auth-context fail-closed and execution."""

from uuid import uuid4

from agentready_action_engine.adapters.demo_business import DemoBusinessAdapter
from agentready_action_engine.engine import ActionEngine
from agentready_action_engine.types import (
    AuthorizationContext,
    AuthorizedExecutionRequest,
    EngineDenial,
    EngineResult,
    PolicyDecisionName,
)


ORG = uuid4()


def _auth(**overrides):
    base = dict(
        agent_id="agent_1",
        organization_id=ORG,
        authn_completed=True,
        authz_completed=True,
        policy_completed=True,
        policy_decision=PolicyDecisionName.ALLOW,
        approval_required=False,
        approval_validated=False,
        approval_id=None,
    )
    base.update(overrides)
    return AuthorizationContext(**base)


def _req(action: str, params: dict, auth: AuthorizationContext, **kwargs):
    return AuthorizedExecutionRequest(
        request_id="req_1",
        correlation_id="corr_1",
        organization_id=ORG,
        action_name=action,
        params=params,
        auth=auth,
        access_level=kwargs.get("access_level", 2),
        input_schema=kwargs.get("input_schema", {"type": "object"}),
        output_schema=kwargs.get("output_schema", {"type": "object"}),
        idempotency_key=kwargs.get("idempotency_key"),
    )


def test_engine_fails_closed_without_authz() -> None:
    engine = ActionEngine(adapter=DemoBusinessAdapter())
    outcome = engine.execute(
        _req("list_services", {}, _auth(authz_completed=False), access_level=2)
    )
    assert isinstance(outcome, EngineDenial)
    assert outcome.code == "AUTHORIZATION_CONTEXT_INVALID"


def test_engine_fails_closed_on_deny_policy() -> None:
    engine = ActionEngine(adapter=DemoBusinessAdapter())
    outcome = engine.execute(
        _req(
            "list_services",
            {},
            _auth(policy_decision=PolicyDecisionName.DENY),
            access_level=2,
        )
    )
    assert isinstance(outcome, EngineDenial)
    assert outcome.code == "POLICY_DENIED"


def test_engine_refuses_requires_approval_without_validation() -> None:
    engine = ActionEngine(adapter=DemoBusinessAdapter())
    outcome = engine.execute(
        _req(
            "book_appointment",
            {"approval_id": "x", "service_id": "svc_consult", "slot_start": "t"},
            _auth(
                policy_decision=PolicyDecisionName.REQUIRES_APPROVAL,
                approval_required=True,
                approval_validated=False,
            ),
            access_level=4,
            idempotency_key="idem_1",
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(outcome, EngineDenial)
    assert outcome.code == "APPROVAL_REQUIRED"


def test_read_then_prepare_then_book() -> None:
    adapter = DemoBusinessAdapter()
    engine = ActionEngine(adapter=adapter)
    listed = engine.execute(_req("list_services", {}, _auth(), access_level=2))
    assert isinstance(listed, EngineResult)
    assert listed.side_effect_committed is False
    assert len(listed.payload["services"]) >= 1

    avail = engine.execute(
        _req(
            "check_availability",
            {"service_id": "svc_consult"},
            _auth(),
            access_level=2,
            input_schema={
                "type": "object",
                "properties": {"service_id": {"type": "string"}},
                "required": ["service_id"],
            },
            output_schema={"type": "object"},
        )
    )
    assert isinstance(avail, EngineResult)
    slot = avail.payload["slots"][0]["slot_start"]

    prepared = engine.execute(
        _req(
            "prepare_booking",
            {"service_id": "svc_consult", "slot_start": slot},
            _auth(),
            access_level=3,
            input_schema={
                "type": "object",
                "properties": {
                    "service_id": {"type": "string"},
                    "slot_start": {"type": "string"},
                },
                "required": ["service_id", "slot_start"],
            },
            output_schema={"type": "object"},
        )
    )
    assert isinstance(prepared, EngineResult)
    approval_id = prepared.payload["approval_id"]
    adapter.mark_approval_approved(ORG, approval_id)

    booked = engine.execute(
        _req(
            "book_appointment",
            {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            },
            _auth(
                approval_required=True,
                approval_validated=True,
                approval_id=approval_id,
                policy_decision=PolicyDecisionName.ALLOW,
            ),
            access_level=4,
            idempotency_key="idem-book-1",
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(booked, EngineResult)
    assert booked.side_effect_committed is True
    assert "booking_id" in booked.payload

    replay = engine.execute(
        _req(
            "book_appointment",
            {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            },
            _auth(
                approval_required=True,
                approval_validated=True,
                approval_id=approval_id,
            ),
            access_level=4,
            idempotency_key="idem-book-1",
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(replay, EngineResult)
    assert replay.idempotent_replay is True
    assert replay.payload["booking_id"] == booked.payload["booking_id"]


def test_idempotency_conflict() -> None:
    adapter = DemoBusinessAdapter()
    engine = ActionEngine(adapter=adapter)
    # Seed approval path quickly via prepare
    prep = engine.execute(
        _req(
            "prepare_booking",
            {"service_id": "svc_consult", "slot_start": "2026-08-09T12:00:00+00:00"},
            _auth(),
            access_level=3,
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(prep, EngineResult)
    aid = prep.payload["approval_id"]
    adapter.mark_approval_approved(ORG, aid)
    params1 = {
        "approval_id": aid,
        "service_id": "svc_consult",
        "slot_start": "2026-08-09T12:00:00+00:00",
    }
    first = engine.execute(
        _req(
            "book_appointment",
            params1,
            _auth(approval_required=True, approval_validated=True, approval_id=aid),
            access_level=4,
            idempotency_key="same",
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(first, EngineResult)
    conflict = engine.execute(
        _req(
            "book_appointment",
            {**params1, "slot_start": "2026-08-09T13:00:00+00:00"},
            _auth(approval_required=True, approval_validated=True, approval_id=aid),
            access_level=4,
            idempotency_key="same",
            input_schema={"type": "object"},
            output_schema={"type": "object"},
        )
    )
    assert isinstance(conflict, EngineDenial)
    assert conflict.code == "IDEMPOTENCY_KEY_CONFLICT"


def test_engine_has_no_authorize_api() -> None:
    engine = ActionEngine(adapter=DemoBusinessAdapter())
    assert not hasattr(engine, "authorize")
    assert not hasattr(engine, "evaluate_policy")
    assert not hasattr(engine, "grant")
