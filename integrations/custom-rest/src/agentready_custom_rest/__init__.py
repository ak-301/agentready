"""Stage 23 — Custom REST business adapter (booking subset).

Mirrors DemoBusinessAdapter surface against an in-process REST-ish SoR.
Not Shopify/Woo; honest custom REST second integration.
"""

from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from agentready_demo_domain.errors import DomainError
from agentready_demo_domain.store import DemoDomainStore


class CustomRestBusinessClient:
    """In-process stand-in for an external custom REST booking API."""

    def __init__(self, store: DemoDomainStore | None = None) -> None:
        self.store = store or DemoDomainStore(business_name="Custom REST Co.")

    def ensure(self, org: UUID) -> None:
        self.store.ensure_seeded(org)

    def get(self, path: str, *, org: UUID) -> dict[str, Any]:
        if path == "/services":
            return {"services": self.store.list_services(org)}
        if path.startswith("/availability"):
            return {"slots": self.store.check_availability(org, "svc_consult")}
        raise DomainError("NOT_FOUND", f"unknown path {path}", 404)

    def post(self, path: str, *, org: UUID, body: dict[str, Any]) -> dict[str, Any]:
        if path == "/bookings":
            return self.store.book_direct(
                org,
                service_id=body["service_id"],
                slot_start=body["slot_start"],
                party_name=(body.get("party") or {}).get("name") or "Guest",
                source="custom_rest",
            )
        raise DomainError("NOT_FOUND", f"unknown path {path}", 404)


class CustomRestBookingAdapter:
    """Action Engine-facing adapter using CustomRestBusinessClient."""

    def __init__(self, client: CustomRestBusinessClient | None = None) -> None:
        self.client = client or CustomRestBusinessClient()

    def list_services(self, organization_id: UUID) -> dict[str, Any]:
        self.client.ensure(organization_id)
        return self.client.get("/services", org=organization_id)

    def check_availability(self, organization_id: UUID, service_id: str) -> dict[str, Any]:
        self.client.ensure(organization_id)
        return {"slots": self.client.store.check_availability(organization_id, service_id)}

    def book_appointment(
        self,
        organization_id: UUID,
        *,
        service_id: str,
        slot_start: str,
        party: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        self.client.ensure(organization_id)
        return self.client.post(
            "/bookings",
            org=organization_id,
            body={"service_id": service_id, "slot_start": slot_start, "party": party or {}},
        )
