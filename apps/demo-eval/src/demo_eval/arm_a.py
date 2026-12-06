"""Arm A — AgentReady control-plane trial (ADR-027)."""

from __future__ import annotations

from time import perf_counter
from typing import Any
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair
from demo_agent import GatewayAgentClient, run_booking_flow
from demo_agent.client import AgentReadyError
from demo_eval.schema import TrialResult


def run_agentready_trial(
    *,
    service_id: str = "svc_consult",
    attempt_book_before_approve: bool = True,
) -> TrialResult:
    """
    Run one Arm A trial through the live Gateway pipeline.

    Lab-only approval: ApprovalLifecycle.approve is a Stage 13 test fixture,
    not production Approver UX (ADR-027).
    """
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )

    def lab_approve(approval_id: str) -> None:
        # TEST FIXTURE ONLY — not production Approver UX
        pair.container.approval_lifecycle.approve(
            organization_id=pair.organization_id,
            approval_id=approval_id,
            decided_by_user_id="lab_fixture_approver",
        )

    t0 = perf_counter()
    steps: list[dict[str, Any]] = []
    try:
        result = run_booking_flow(
            client,
            service_id=service_id,
            approve=lab_approve,
            attempt_book_before_approve=attempt_book_before_approve,
        )
        elapsed = round((perf_counter() - t0) * 1000, 3)
        for s in result.metrics.steps:
            steps.append(
                {
                    "step": s.step,
                    "duration_ms": s.duration_ms,
                    "ok": s.ok,
                    "detail": s.detail,
                }
            )
        success = bool(result.booking_id) and result.status == "confirmed"
        return TrialResult(
            arm="agentready",
            task="appointment_booking",
            task_success=success,
            task_failure_reason=None if success else "booking_incomplete",
            total_elapsed_ms=elapsed,
            interaction_step_count=len(steps),
            failure_class=None if success else "execution",
            approval_required=True,
            approval_outcome="approved",
            execution_outcome="success" if success else "error",
            steps=steps,
            meta={
                "organization_id": str(pair.organization_id),
                "booking_id": result.booking_id,
                "approval_id": result.approval_id,
                "lab_approve_fixture": True,
                "control_plane": True,
                # Explicitly omit agent token
            },
        )
    except AgentReadyError as exc:
        elapsed = round((perf_counter() - t0) * 1000, 3)
        klass = _failure_class(exc.code)
        return TrialResult(
            arm="agentready",
            task="appointment_booking",
            task_success=False,
            task_failure_reason=exc.code or str(exc),
            total_elapsed_ms=elapsed,
            interaction_step_count=len(steps) or 1,
            failure_class=klass,
            approval_required=True,
            approval_outcome="n/a",
            execution_outcome="denied" if klass in {"auth", "policy", "approval"} else "error",
            steps=steps,
            meta={
                "organization_id": str(pair.organization_id),
                "error_code": exc.code,
                "lab_approve_fixture": True,
                "control_plane": True,
            },
        )


def run_agentready_deny_without_approve_trial() -> TrialResult:
    """Negative measurement: AgentReady arm fails closed without lab approve."""
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )
    t0 = perf_counter()
    result = run_booking_flow(client, approve=None, attempt_book_before_approve=True)
    elapsed = round((perf_counter() - t0) * 1000, 3)
    steps = [
        {"step": s.step, "duration_ms": s.duration_ms, "ok": s.ok, "detail": s.detail}
        for s in result.metrics.steps
    ]
    return TrialResult(
        arm="agentready",
        task="appointment_booking",
        task_success=False,
        task_failure_reason="stopped_before_approve",
        total_elapsed_ms=elapsed,
        interaction_step_count=len(steps),
        failure_class="approval",
        approval_required=True,
        approval_outcome="pending",
        execution_outcome="denied",
        steps=steps,
        meta={
            "organization_id": str(pair.organization_id),
            "approval_id": result.approval_id,
            "lab_approve_fixture": False,
            "control_plane": True,
        },
    )


def _failure_class(code: str | None) -> str:
    if not code:
        return "error"
    c = code.upper()
    if "UNAUTH" in c or "TOKEN" in c or "REPLAY" in c:
        return "auth"
    if "PERMISSION" in c or "POLICY" in c:
        return "policy"
    if "APPROVAL" in c:
        return "approval"
    if "SLOT" in c or "NO_SLOTS" in c:
        return "slot"
    return "error"
