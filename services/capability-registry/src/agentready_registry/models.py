"""Capability Registry domain models (generic; not salon/booking-product types)."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any
from uuid import UUID


class AvailabilityStatus(str, Enum):
    ENABLED = "enabled"
    DISABLED = "disabled"
    DEPRECATED = "deprecated"


class AccessLevel(int, Enum):
    READ = 1
    DISCOVER_RECOMMEND = 2
    REQUEST_PREPARE = 3
    EXECUTE = 4


class RiskLevel(str, Enum):
    """Informative risk classification for agents — not an authorization decision."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class PolicyHint(str, Enum):
    """Discovery hint only. MUST NOT replace server-side policy evaluation."""

    ALLOW = "allow"
    DENY = "deny"
    REQUIRES_APPROVAL = "requires_approval"


@dataclass(frozen=True, slots=True)
class ActionDefinition:
    """Named action under a capability. Descriptive metadata only."""

    name: str
    capability_name: str
    description: str
    access_level: AccessLevel
    risk_level: RiskLevel
    required_permissions: tuple[str, ...]
    input_schema: dict[str, Any]
    output_schema: dict[str, Any]
    interface_version: str
    status: AvailabilityStatus
    default_policy_hint: PolicyHint
    requires_approval_boundary: bool
    # Tenant that owns this registration (copied from capability for convenience).
    organization_id: UUID


@dataclass(frozen=True, slots=True)
class CapabilityDefinition:
    """Named business ability grouping actions. Capability/action generic."""

    name: str
    description: str
    interface_version: str
    status: AvailabilityStatus
    organization_id: UUID
    actions: tuple[ActionDefinition, ...] = field(default_factory=tuple)


@dataclass(frozen=True, slots=True)
class OrganizationRegistryState:
    """Tenant ownership record for registry contents."""

    organization_id: UUID
    provisioned: bool
    aas_profile: str | None = None
