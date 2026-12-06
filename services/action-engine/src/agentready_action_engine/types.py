"""Action Engine request/result types. No authorization decisions live here."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any
from uuid import UUID


class PolicyDecisionName(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REQUIRES_APPROVAL = "REQUIRES_APPROVAL"


@dataclass(frozen=True, slots=True)
class AuthorizationContext:
    """
    Proof that upstream control boundaries completed.

    The Action Engine MUST fail closed if this context is missing/invalid.
    It MUST NOT invent or repair authorization.
    """

    agent_id: str
    organization_id: UUID
    authn_completed: bool
    authz_completed: bool
    policy_completed: bool
    policy_decision: PolicyDecisionName
    approval_required: bool
    approval_validated: bool
    approval_id: str | None = None


@dataclass(frozen=True, slots=True)
class AuthorizedExecutionRequest:
    """Already-authorized execution request handed to the Action Engine."""

    request_id: str
    correlation_id: str
    organization_id: UUID
    action_name: str
    params: dict[str, Any]
    auth: AuthorizationContext
    idempotency_key: str | None = None
    access_level: int = 1
    input_schema: dict[str, Any] = field(default_factory=dict)
    output_schema: dict[str, Any] = field(default_factory=dict)
    capability_name: str = ""


@dataclass(slots=True)
class EngineDenial:
    code: str
    message: str
    http_status: int
    retryable: bool = False
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class EngineResult:
    payload: dict[str, Any]
    side_effect_committed: bool
    idempotent_replay: bool = False
