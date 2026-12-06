"""Unit — Approval lifecycle states and binding."""

from datetime import timedelta
from uuid import uuid4

import pytest

from agentready_approval.digest import parameter_digest
from agentready_approval.service import ApprovalLifecycle
from agentready_approval.store import InMemoryApprovalStore
from agentready_approval.types import ApprovalError, ApprovalStatus
from agentready_policy.logging import DecisionLog


ORG = uuid4()


def _lifecycle(**kwargs) -> ApprovalLifecycle:
    return ApprovalLifecycle(InMemoryApprovalStore(), decision_log=DecisionLog(), **kwargs)


def test_create_approve_validate_execute() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "2026-08-10T12:00:00+00:00"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="agent_1",
        user_id="user_1",
        requested_action="book_appointment",
        params=params,
        request_id="req_create",
    )
    assert rec.status is ApprovalStatus.PENDING
    assert rec.parameter_digest == parameter_digest("book_appointment", params)

    life.approve(
        organization_id=ORG,
        approval_id=rec.approval_id,
        decided_by_user_id="user_1",
    )
    validated = life.validate_for_execute(
        organization_id=ORG,
        agent_id="agent_1",
        approval_id=rec.approval_id,
        requested_action="book_appointment",
        params=params,
        request_id="req_book",
    )
    assert validated.status is ApprovalStatus.APPROVED
    life.mark_executed(organization_id=ORG, approval_id=rec.approval_id)
    assert life.get(ORG, rec.approval_id).status is ApprovalStatus.EXECUTED

    kinds = {r.kind for r in life._log.records}  # noqa: SLF001
    assert "approval" in kinds


def test_reject_blocks_execute() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "t"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="a",
        user_id="u",
        requested_action="book_appointment",
        params=params,
    )
    life.reject(organization_id=ORG, approval_id=rec.approval_id, decided_by_user_id="u")
    with pytest.raises(ApprovalError) as ei:
        life.validate_for_execute(
            organization_id=ORG,
            agent_id="a",
            approval_id=rec.approval_id,
            requested_action="book_appointment",
            params=params,
        )
    assert ei.value.code == "APPROVAL_REQUIRED"


def test_cancel_blocks_execute() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "t"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="a",
        user_id="u",
        requested_action="book_appointment",
        params=params,
    )
    life.cancel(organization_id=ORG, approval_id=rec.approval_id, decided_by_user_id="u")
    with pytest.raises(ApprovalError) as ei:
        life.validate_for_execute(
            organization_id=ORG,
            agent_id="a",
            approval_id=rec.approval_id,
            requested_action="book_appointment",
            params=params,
        )
    assert ei.value.code == "APPROVAL_REQUIRED"


def test_expiration() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "t"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="a",
        user_id="u",
        requested_action="book_appointment",
        params=params,
        ttl=timedelta(seconds=-1),
    )
    got = life.get(ORG, rec.approval_id)
    assert got is not None
    assert got.status is ApprovalStatus.EXPIRED
    with pytest.raises(ApprovalError) as ei:
        life.validate_for_execute(
            organization_id=ORG,
            agent_id="a",
            approval_id=rec.approval_id,
            requested_action="book_appointment",
            params=params,
        )
    assert ei.value.code == "APPROVAL_EXPIRED"


def test_digest_mismatch() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "t1"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="a",
        user_id="u",
        requested_action="book_appointment",
        params=params,
    )
    life.approve(organization_id=ORG, approval_id=rec.approval_id, decided_by_user_id="u")
    with pytest.raises(ApprovalError) as ei:
        life.validate_for_execute(
            organization_id=ORG,
            agent_id="a",
            approval_id=rec.approval_id,
            requested_action="book_appointment",
            params={"service_id": "svc_consult", "slot_start": "t2"},
        )
    assert ei.value.code == "APPROVAL_DIGEST_MISMATCH"


def test_agent_binding_mismatch() -> None:
    life = _lifecycle()
    params = {"service_id": "svc_consult", "slot_start": "t"}
    rec = life.create_pending(
        organization_id=ORG,
        agent_id="agent_a",
        user_id="u",
        requested_action="book_appointment",
        params=params,
    )
    life.approve(organization_id=ORG, approval_id=rec.approval_id, decided_by_user_id="u")
    with pytest.raises(ApprovalError) as ei:
        life.validate_for_execute(
            organization_id=ORG,
            agent_id="agent_b",
            approval_id=rec.approval_id,
            requested_action="book_appointment",
            params=params,
        )
    assert ei.value.code == "APPROVAL_BINDING_MISMATCH"
