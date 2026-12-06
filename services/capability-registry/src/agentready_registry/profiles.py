"""AAS v0.1 MVP profile templates — first demonstration workflow, not a salon registry.

Capability names follow AAS (`services`, `availability`, `booking`, `discovery`).
Core types remain generic CapabilityDefinition / ActionDefinition.
"""

from __future__ import annotations

from typing import Any
from uuid import UUID

from agentready_registry.models import (
    AccessLevel,
    ActionDefinition,
    AvailabilityStatus,
    CapabilityDefinition,
    PolicyHint,
    RiskLevel,
)

AAS_INTERFACE_VERSION = "0.1"
MVP_PROFILE_ID = "aas_v0_1_demo_workflow"


def _object_schema(properties: dict[str, Any], required: list[str] | None = None) -> dict[str, Any]:
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": properties,
        "required": required or [],
    }


def build_mvp_capabilities(organization_id: UUID) -> tuple[CapabilityDefinition, ...]:
    """Return tenant-owned MVP capability set for the first demo workflow profile."""

    discovery_actions = (
        ActionDefinition(
            name="get_discovery",
            capability_name="discovery",
            description="Return the AAS discovery document for this business interface",
            access_level=AccessLevel.DISCOVER_RECOMMEND,
            risk_level=RiskLevel.LOW,
            required_permissions=("discovery:read",),
            input_schema=_object_schema({}),
            output_schema={
                "type": "object",
                "properties": {
                    "aas_version": {"type": "string"},
                    "interface_version": {"type": "string"},
                    "organization_id": {"type": "string"},
                    "provisioned": {"type": "boolean"},
                    "aas_profile": {"type": ["string", "null"]},
                    "capabilities": {"type": "array"},
                    "notices": {"type": "array"},
                },
                "required": ["aas_version", "capabilities", "notices"],
                "additionalProperties": True,
            },
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
        ActionDefinition(
            name="list_capabilities",
            capability_name="discovery",
            description="List capability summaries registered for this business",
            access_level=AccessLevel.DISCOVER_RECOMMEND,
            risk_level=RiskLevel.LOW,
            required_permissions=("discovery:read",),
            input_schema=_object_schema({}),
            output_schema={
                "type": "object",
                "properties": {
                    "organization_id": {"type": "string"},
                    "capabilities": {"type": "array"},
                    "notices": {"type": "array"},
                },
                "required": ["capabilities"],
                "additionalProperties": True,
            },
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
    )

    services_actions = (
        ActionDefinition(
            name="list_services",
            capability_name="services",
            description="List services exposed by the business",
            access_level=AccessLevel.DISCOVER_RECOMMEND,
            risk_level=RiskLevel.LOW,
            required_permissions=("services:read",),
            input_schema=_object_schema(
                {"query": {"type": "string"}},
            ),
            output_schema=_object_schema({"services": {"type": "array"}}),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
        ActionDefinition(
            name="search_services",
            capability_name="services",
            description="Search services with a query string",
            access_level=AccessLevel.DISCOVER_RECOMMEND,
            risk_level=RiskLevel.LOW,
            required_permissions=("services:read",),
            input_schema=_object_schema({"query": {"type": "string"}}, ["query"]),
            output_schema=_object_schema({"services": {"type": "array"}}),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
        ActionDefinition(
            name="get_service",
            capability_name="services",
            description="Get a single service by id",
            access_level=AccessLevel.READ,
            risk_level=RiskLevel.LOW,
            required_permissions=("services:read",),
            input_schema=_object_schema({"service_id": {"type": "string"}}, ["service_id"]),
            output_schema=_object_schema({"service": {"type": "object"}}),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
    )

    availability_actions = (
        ActionDefinition(
            name="check_availability",
            capability_name="availability",
            description="Check availability for a service/time window",
            access_level=AccessLevel.DISCOVER_RECOMMEND,
            risk_level=RiskLevel.LOW,
            required_permissions=("availability:read",),
            input_schema=_object_schema(
                {
                    "service_id": {"type": "string"},
                    "window_start": {"type": "string"},
                    "window_end": {"type": "string"},
                },
                ["service_id"],
            ),
            output_schema=_object_schema({"slots": {"type": "array"}}),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
    )

    # First demonstration workflow capability (AAS MVP) — not a salon-specific core type.
    booking_actions = (
        ActionDefinition(
            name="prepare_booking",
            capability_name="booking",
            description="Prepare a booking request (no final commit)",
            access_level=AccessLevel.REQUEST_PREPARE,
            risk_level=RiskLevel.MEDIUM,
            required_permissions=("booking:prepare",),
            input_schema=_object_schema(
                {
                    "service_id": {"type": "string"},
                    "slot_start": {"type": "string"},
                    "party": {"type": "object"},
                },
                ["service_id", "slot_start"],
            ),
            output_schema=_object_schema(
                {
                    "approval_id": {"type": "string"},
                    "expires_at": {"type": "string"},
                    "status": {"type": "string"},
                },
                ["approval_id", "expires_at"],
            ),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.ALLOW,
            requires_approval_boundary=False,
            organization_id=organization_id,
        ),
        ActionDefinition(
            name="book_appointment",
            capability_name="booking",
            description="Execute a booking after approval binding (demo workflow)",
            access_level=AccessLevel.EXECUTE,
            risk_level=RiskLevel.HIGH,
            required_permissions=("booking:execute",),
            input_schema=_object_schema(
                {
                    "approval_id": {"type": "string"},
                    "service_id": {"type": "string"},
                    "slot_start": {"type": "string"},
                },
                ["approval_id", "service_id", "slot_start"],
            ),
            output_schema=_object_schema(
                {
                    "booking_id": {"type": "string"},
                    "status": {"type": "string"},
                },
                ["booking_id"],
            ),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            default_policy_hint=PolicyHint.REQUIRES_APPROVAL,
            requires_approval_boundary=True,
            organization_id=organization_id,
        ),
    )

    return (
        CapabilityDefinition(
            name="discovery",
            description="Capability and action discovery for the agent interface",
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            organization_id=organization_id,
            actions=discovery_actions,
        ),
        CapabilityDefinition(
            name="services",
            description="Service catalog read/discover actions",
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            organization_id=organization_id,
            actions=services_actions,
        ),
        CapabilityDefinition(
            name="availability",
            description="Availability check actions",
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            organization_id=organization_id,
            actions=availability_actions,
        ),
        CapabilityDefinition(
            name="booking",
            description=(
                "First demonstration workflow (appointment booking). "
                "Not the AgentReady product identity."
            ),
            interface_version=AAS_INTERFACE_VERSION,
            status=AvailabilityStatus.ENABLED,
            organization_id=organization_id,
            actions=booking_actions,
        ),
    )
