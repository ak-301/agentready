"""Stage 13 — demo agent drives the full control path via tools."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair
from demo_agent import GatewayAgentClient, run_booking_flow
from demo_agent.client import AgentReadyError


def test_demo_agent_happy_path_discover_to_confirmation() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    human = TestClient(pair.human_app)
    gw = TestClient(pair.gateway_app)
    client = GatewayAgentClient(
        http=gw,
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )

    def approve(approval_id: str) -> None:
        pair.container.approval_lifecycle.approve(
            organization_id=pair.organization_id,
            approval_id=approval_id,
            decided_by_user_id="demo_approver",
        )

    result = run_booking_flow(client, service_id="svc_consult", approve=approve)
    assert result.booking_id
    assert result.status == "confirmed"
    assert result.stopped_before_approve is False
    assert any(s.step == "discover" and s.ok for s in result.metrics.steps)
    assert any(s.step == "book_before_approve" and s.ok for s in result.metrics.steps)
    assert any(s.step == "human_approve" and s.ok for s in result.metrics.steps)
    assert any(s.step == "book_appointment" and s.ok for s in result.metrics.steps)
    assert result.metrics.browser_baseline_ms is None

    # Confirmation visible on human SoR (dual interface)
    bookings = human.get("/api/bookings").json()["bookings"]
    assert any(b["booking_id"] == result.booking_id for b in bookings)

    # Human site unchanged role
    assert "Cedar" in human.get("/").text


def test_demo_agent_stops_without_approver_hook() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )
    result = run_booking_flow(client, approve=None)
    assert result.stopped_before_approve is True
    assert result.booking_id is None
    assert result.approval_id.startswith("apr_")


def test_demo_agent_rejected_approval_cannot_book() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )

    def reject(approval_id: str) -> None:
        pair.container.approval_lifecycle.reject(
            organization_id=pair.organization_id,
            approval_id=approval_id,
            decided_by_user_id="demo_approver",
            reason="not now",
        )

    # Run through prepare, then reject instead of approve, then book must fail
    partial = run_booking_flow(client, approve=None, attempt_book_before_approve=True)
    reject(partial.approval_id)

    try:
        client.book_appointment(
            approval_id=partial.approval_id,
            service_id=partial.service_id,
            slot_start=partial.slot_start,
            idempotency_key=f"reject-{uuid4()}",
            expect_ok=True,
        )
        raise AssertionError("expected book after reject to fail")
    except AgentReadyError as exc:
        assert exc.status_code == 403
        assert exc.code in {
            "APPROVAL_REQUIRED",
            "APPROVAL_INVALID",
            "POLICY_DENIED",
            "PERMISSION_DENIED",
        }
