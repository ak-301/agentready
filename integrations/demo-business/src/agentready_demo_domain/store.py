"""In-memory demo business system of record (services, slots, bookings).

Shared by:
- Human website (direct domain API — never via Agent Gateway)
- DemoBusinessAdapter (agent path via Action Engine only)

Control-plane concerns (AuthN/AuthZ/Policy/Approval) MUST NOT live here.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any
from uuid import UUID, uuid4

from agentready_demo_domain.errors import DomainError


@dataclass
class OrgLedger:
    services: dict[str, dict[str, Any]] = field(default_factory=dict)
    slots: list[dict[str, Any]] = field(default_factory=list)
    bookings: dict[str, dict[str, Any]] = field(default_factory=dict)
    # Thin mirror for adapter local-approval tests / agent prepare intent
    approval_mirrors: dict[str, dict[str, Any]] = field(default_factory=dict)


class DemoDomainStore:
    """Tenant-scoped demo SoR. Process-local; not durable; not production."""

    def __init__(self, *, business_name: str = "Cedar & Co.") -> None:
        self.business_name = business_name
        self._orgs: dict[UUID, OrgLedger] = {}

    def ensure_seeded(self, organization_id: UUID) -> OrgLedger:
        if organization_id in self._orgs:
            return self._orgs[organization_id]
        ledger = OrgLedger()
        ledger.services = {
            "svc_consult": {
                "service_id": "svc_consult",
                "name": "Consultation",
                "duration_minutes": 30,
                "summary": "Focused working session for planning and decisions.",
            },
            "svc_followup": {
                "service_id": "svc_followup",
                "name": "Follow-up",
                "duration_minutes": 15,
                "summary": "Short check-in after an earlier session.",
            },
        }
        start = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0) + timedelta(
            days=1
        )
        ledger.slots = [
            {
                "slot_id": f"slot_{i}",
                "service_id": "svc_consult",
                "slot_start": (start + timedelta(hours=i)).isoformat(),
                "available": True,
            }
            for i in range(3)
        ]
        self._orgs[organization_id] = ledger
        return ledger

    def list_services(self, organization_id: UUID) -> list[dict[str, Any]]:
        ledger = self.ensure_seeded(organization_id)
        return list(ledger.services.values())

    def search_services(self, organization_id: UUID, query: str) -> list[dict[str, Any]]:
        q = query.lower()
        return [s for s in self.list_services(organization_id) if q in s["name"].lower()]

    def get_service(self, organization_id: UUID, service_id: str) -> dict[str, Any]:
        ledger = self.ensure_seeded(organization_id)
        svc = ledger.services.get(service_id)
        if svc is None:
            raise DomainError("NOT_FOUND", f"Unknown service_id '{service_id}'", 404)
        return svc

    def check_availability(
        self, organization_id: UUID, service_id: str
    ) -> list[dict[str, Any]]:
        ledger = self.ensure_seeded(organization_id)
        if service_id not in ledger.services:
            raise DomainError("NOT_FOUND", f"Unknown service_id '{service_id}'", 404)
        return [
            s
            for s in ledger.slots
            if s["service_id"] == service_id and s.get("available", True)
        ]

    def book_direct(
        self,
        organization_id: UUID,
        *,
        service_id: str,
        slot_start: str,
        party_name: str,
        source: str = "human_website",
    ) -> dict[str, Any]:
        """Human-site booking — does not use AgentReady approval."""
        ledger = self.ensure_seeded(organization_id)
        if service_id not in ledger.services:
            raise DomainError("NOT_FOUND", f"Unknown service_id '{service_id}'", 404)
        slot = next(
            (
                s
                for s in ledger.slots
                if s["service_id"] == service_id
                and s["slot_start"] == slot_start
                and s.get("available", True)
            ),
            None,
        )
        if slot is None:
            raise DomainError("SLOT_UNAVAILABLE", "Selected slot is not available", 409)
        bid = f"bk_{uuid4().hex[:12]}"
        booking = {
            "booking_id": bid,
            "service_id": service_id,
            "service_name": ledger.services[service_id]["name"],
            "slot_start": slot_start,
            "party_name": party_name,
            "status": "confirmed",
            "source": source,
            "organization_id": str(organization_id),
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        ledger.bookings[bid] = booking
        slot["available"] = False
        return booking

    def commit_agent_booking(
        self,
        organization_id: UUID,
        *,
        approval_id: str,
        service_id: str,
        slot_start: str,
    ) -> dict[str, Any]:
        """Agent-path commit after control-plane approval validation."""
        ledger = self.ensure_seeded(organization_id)
        # Prefer intent from approval mirror when present
        mirror = ledger.approval_mirrors.get(approval_id)
        if mirror is not None:
            if mirror.get("service_id") != service_id or mirror.get("slot_start") != slot_start:
                raise DomainError(
                    "APPROVAL_DIGEST_MISMATCH",
                    "Booking params do not match approved prepare",
                    400,
                )
            if mirror.get("booking_id") and mirror["booking_id"] in ledger.bookings:
                return ledger.bookings[mirror["booking_id"]]

        slot = next(
            (
                s
                for s in ledger.slots
                if s["service_id"] == service_id and s["slot_start"] == slot_start
            ),
            None,
        )
        if slot is not None and not slot.get("available", True):
            raise DomainError("SLOT_UNAVAILABLE", "Selected slot is not available", 409)

        bid = f"bk_{uuid4().hex[:12]}"
        booking = {
            "booking_id": bid,
            "service_id": service_id,
            "service_name": ledger.services.get(service_id, {}).get("name", service_id),
            "slot_start": slot_start,
            "party_name": (mirror or {}).get("party") or "agent_guest",
            "status": "confirmed",
            "source": "agent_via_agentready",
            "approval_id": approval_id,
            "organization_id": str(organization_id),
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        ledger.bookings[bid] = booking
        if slot is not None:
            slot["available"] = False
        if mirror is not None:
            mirror["status"] = "EXECUTED"
            mirror["booking_id"] = bid
        return booking

    def put_approval_mirror(self, organization_id: UUID, mirror: dict[str, Any]) -> None:
        ledger = self.ensure_seeded(organization_id)
        ledger.approval_mirrors[mirror["approval_id"]] = mirror

    def get_approval_mirror(
        self, organization_id: UUID, approval_id: str
    ) -> dict[str, Any] | None:
        ledger = self._orgs.get(organization_id)
        if ledger is None:
            return None
        return ledger.approval_mirrors.get(approval_id)

    def cancel_booking(self, organization_id: UUID, booking_id: str) -> dict[str, Any]:
        """Human-site cancel — domain only; not an agent EXECUTE action in Stage 12."""
        ledger = self.ensure_seeded(organization_id)
        booking = ledger.bookings.get(booking_id)
        if booking is None:
            raise DomainError("NOT_FOUND", "Unknown booking_id", 404)
        if booking.get("status") == "cancelled":
            return booking
        booking["status"] = "cancelled"
        for slot in ledger.slots:
            if (
                slot["service_id"] == booking["service_id"]
                and slot["slot_start"] == booking["slot_start"]
            ):
                slot["available"] = True
        return booking

    def list_bookings(self, organization_id: UUID) -> list[dict[str, Any]]:
        ledger = self.ensure_seeded(organization_id)
        return list(ledger.bookings.values())

    def get_booking(self, organization_id: UUID, booking_id: str) -> dict[str, Any]:
        ledger = self.ensure_seeded(organization_id)
        booking = ledger.bookings.get(booking_id)
        if booking is None:
            raise DomainError("NOT_FOUND", "Unknown booking_id", 404)
        return booking
