"""Shared domain types for the control-plane gateway (capability/action generic)."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any
from uuid import UUID


class AccessLevel(int, Enum):
    READ = 1
    DISCOVER_RECOMMEND = 2
    REQUEST_PREPARE = 3
    EXECUTE = 4


class PolicyDecision(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REQUIRES_APPROVAL = "REQUIRES_APPROVAL"


@dataclass(frozen=True, slots=True)
class ActionDescriptor:
    """Catalog entry — generic AAS action, not a booking-product type."""

    name: str
    capability: str
    access_level: AccessLevel
    # Whether the approval boundary must be consulted before execution handoff.
    requires_approval_boundary: bool


@dataclass(slots=True)
class Principal:
    """Verified identity only. attributes MUST NOT be treated as permissions/grants."""

    agent_id: str
    organization_id: UUID
    # Optional display/debug only — never a permission, role-grant, consent, or approval signal.
    attributes: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class BoundaryDenial:
    """Explicit fail-closed outcome from a boundary."""

    code: str
    message: str
    http_status: int
    retryable: bool = False
    component: str | None = None
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class PipelineContext:
    """Mutable request context flowing through the gateway pipeline."""

    request_id: str
    correlation_id: str
    business_id: UUID
    action_name: str | None
    raw_headers: dict[str, str]
    raw_body: dict[str, Any] | None
    params: dict[str, Any] = field(default_factory=dict)
    principal: Principal | None = None
    action: ActionDescriptor | None = None
    policy_decision: PolicyDecision | None = None
    rate_limit_enforced: bool = False
    # Upstream control flags — Action Engine requires these (fail closed if false).
    authn_completed: bool = False
    authz_completed: bool = False
    policy_completed: bool = False
    approval_validated: bool = False
    approval_id: str | None = None
    idempotency_key: str | None = None
    # Client-supplied authority fields stripped during validation (security).
    stripped_client_authority_keys: list[str] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)
