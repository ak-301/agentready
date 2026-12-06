"""End-to-end booking demonstration workflow for the Stage 13 demo agent."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from time import perf_counter
from typing import Any
from uuid import uuid4

from demo_agent.client import AgentReadyError, GatewayAgentClient
from demo_agent.metrics import FlowMetrics
from demo_agent import tools


Approver = Callable[[str], None]


@dataclass
class BookingFlowResult:
    service_id: str
    slot_start: str
    approval_id: str
    booking_id: str | None
    status: str | None
    metrics: FlowMetrics
    discovery: dict[str, Any] = field(default_factory=dict)
    services: list[dict[str, Any]] = field(default_factory=list)
    stopped_before_approve: bool = False


def run_booking_flow(
    client: GatewayAgentClient,
    *,
    service_id: str = "svc_consult",
    approve: Approver | None = None,
    party: dict[str, Any] | None = None,
    idempotency_key: str | None = None,
    attempt_book_before_approve: bool = True,
) -> BookingFlowResult:
    """
    Run discover → availability → prepare → (optional pre-approve deny) → approve → book.

    `approve` is required to complete booking. If omitted, the flow stops after prepare
    with `stopped_before_approve=True` (agent cannot self-approve).
    """
    metrics = FlowMetrics()
    idem = idempotency_key or f"demo-agent-{uuid4()}"

    t0 = perf_counter()
    discovery = tools.tool_discover(client)
    metrics.record("discover", t0, ok=True)

    t0 = perf_counter()
    tools.tool_list_capabilities(client)
    metrics.record("list_capabilities", t0, ok=True)

    t0 = perf_counter()
    services = tools.tool_list_services(client)
    metrics.record("list_services", t0, ok=True, detail=f"count={len(services)}")

    t0 = perf_counter()
    slots = tools.tool_check_availability(client, service_id=service_id)
    if not slots:
        metrics.record("check_availability", t0, ok=False, detail="no_slots")
        raise AgentReadyError("No available slots for service", code="NO_SLOTS")
    slot_start = slots[0]["slot_start"]
    metrics.record("check_availability", t0, ok=True, detail=slot_start)

    t0 = perf_counter()
    prepared = tools.tool_prepare_booking(
        client,
        service_id=service_id,
        slot_start=slot_start,
        party=party,
    )
    approval_id = prepared["approval_id"]
    metrics.record("prepare_booking", t0, ok=True, detail=approval_id)

    if attempt_book_before_approve:
        t0 = perf_counter()
        denied = tools.tool_book_appointment(
            client,
            approval_id=approval_id,
            service_id=service_id,
            slot_start=slot_start,
            idempotency_key=f"{idem}-preapprove",
            expect_ok=False,
        )
        policy = (denied.get("policy") or {}).get("decision")
        ok = denied.get("error") is not None and policy == "REQUIRES_APPROVAL"
        metrics.record(
            "book_before_approve",
            t0,
            ok=ok,
            detail=policy or (denied.get("error") or {}).get("code"),
        )
        if not ok:
            raise AgentReadyError(
                "Expected REQUIRES_APPROVAL before human approve",
                code="UNEXPECTED_PREAPPROVE",
                body=denied,
            )

    if approve is None:
        return BookingFlowResult(
            service_id=service_id,
            slot_start=slot_start,
            approval_id=approval_id,
            booking_id=None,
            status=None,
            metrics=metrics,
            discovery=discovery if isinstance(discovery, dict) else {},
            services=services,
            stopped_before_approve=True,
        )

    t0 = perf_counter()
    approve(approval_id)
    metrics.record("human_approve", t0, ok=True)

    t0 = perf_counter()
    booked = tools.tool_book_appointment(
        client,
        approval_id=approval_id,
        service_id=service_id,
        slot_start=slot_start,
        idempotency_key=idem,
        expect_ok=True,
    )
    result = booked["result"]
    metrics.record("book_appointment", t0, ok=True, detail=result.get("booking_id"))

    return BookingFlowResult(
        service_id=service_id,
        slot_start=slot_start,
        approval_id=approval_id,
        booking_id=result.get("booking_id"),
        status=result.get("status"),
        metrics=metrics,
        discovery=discovery if isinstance(discovery, dict) else {},
        services=services,
        stopped_before_approve=False,
    )
