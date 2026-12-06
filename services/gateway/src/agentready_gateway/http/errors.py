"""AAS-aligned structured errors and HTTP mapping."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from agentready_gateway.domain.types import BoundaryDenial


class ErrorBody(BaseModel):
    code: str
    message: str
    retryable: bool = False
    details: dict[str, Any] = Field(default_factory=dict)


def denial_to_error(denial: BoundaryDenial) -> ErrorBody:
    details = dict(denial.details)
    if denial.component:
        details.setdefault("component", denial.component)
    return ErrorBody(
        code=denial.code,
        message=denial.message,
        retryable=denial.retryable,
        details=details,
    )


# Client-supplied keys that must never be treated as authority (request body).
FORBIDDEN_CLIENT_AUTHORITY_KEYS = frozenset(
    {
        "policy",
        "policy_decision",
        "decision",
        "approved",
        "permission",
        "permissions",
        "grants",
        "authorization",
        "authz",
        "principal",
        "organization_id",  # tenant comes from path + AuthN binding, not body claim alone
        "agent_id",
    }
)

# Execution results must not mint authority; descriptive tenant fields from registry are OK.
FORBIDDEN_RESULT_AUTHORITY_KEYS = frozenset(
    {
        "policy",
        "policy_decision",
        "decision",
        "approved",
        "permission",
        "permissions",
        "grants",
        "authorization",
        "authz",
        "principal",
        "agent_id",
    }
)
