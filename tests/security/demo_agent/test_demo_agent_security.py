"""Security: demo agent cannot self-approve or bypass control plane."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair
from demo_agent import GatewayAgentClient, run_booking_flow
from demo_agent.client import AgentReadyError


def test_demo_agent_cannot_book_without_human_approve() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token=pair.agent_token,
    )
    partial = run_booking_flow(client, approve=None)
    try:
        client.book_appointment(
            approval_id=partial.approval_id,
            service_id=partial.service_id,
            slot_start=partial.slot_start,
            idempotency_key=f"no-approve-{uuid4()}",
        )
        raise AssertionError("book without approve must fail")
    except AgentReadyError as exc:
        assert exc.status_code == 403
        assert (exc.body.get("policy") or {}).get("decision") == "REQUIRES_APPROVAL"


def test_demo_agent_unauthenticated_discover_denied() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = GatewayAgentClient(
        http=TestClient(pair.gateway_app),
        organization_id=pair.organization_id,
        token="not-a-real-token",
    )
    try:
        client.get_discovery()
        raise AssertionError("expected auth failure")
    except AgentReadyError as exc:
        assert exc.status_code in (401, 403)
