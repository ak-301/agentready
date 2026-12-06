"""Named tool surface used by the Stage 13 demo agent.

Each tool is a thin wrapper over GatewayAgentClient — no local authority claims.
"""

from __future__ import annotations

from typing import Any

from demo_agent.client import GatewayAgentClient


def tool_discover(client: GatewayAgentClient) -> dict[str, Any]:
    return client.get_discovery()["result"]


def tool_list_capabilities(client: GatewayAgentClient) -> dict[str, Any]:
    return client.list_capabilities()["result"]


def tool_list_services(client: GatewayAgentClient) -> list[dict[str, Any]]:
    return client.list_services()["result"]["services"]


def tool_check_availability(client: GatewayAgentClient, *, service_id: str) -> list[dict[str, Any]]:
    return client.check_availability(service_id=service_id)["result"]["slots"]


def tool_prepare_booking(
    client: GatewayAgentClient,
    *,
    service_id: str,
    slot_start: str,
    party: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return client.prepare_booking(
        service_id=service_id,
        slot_start=slot_start,
        party=party,
    )["result"]


def tool_book_appointment(
    client: GatewayAgentClient,
    *,
    approval_id: str,
    service_id: str,
    slot_start: str,
    idempotency_key: str,
    expect_ok: bool = True,
) -> dict[str, Any]:
    return client.book_appointment(
        approval_id=approval_id,
        service_id=service_id,
        slot_start=slot_start,
        idempotency_key=idempotency_key,
        expect_ok=expect_ok,
    )
