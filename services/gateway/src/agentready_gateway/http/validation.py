"""Request validation for the REST AAS binding."""

from __future__ import annotations

from typing import Any
from uuid import UUID

from agentready_gateway.domain.types import BoundaryDenial, PipelineContext
from agentready_gateway.http.errors import FORBIDDEN_CLIENT_AUTHORITY_KEYS, FORBIDDEN_RESULT_AUTHORITY_KEYS


def parse_business_id(raw: str) -> UUID | BoundaryDenial:
    try:
        return UUID(raw)
    except ValueError:
        return BoundaryDenial(
            code="VALIDATION_FAILED",
            message="business_id must be a UUID",
            http_status=400,
            component="validation",
            details={"field": "business_id"},
        )


def validate_and_sanitize_body(
    ctx: PipelineContext,
    body: dict[str, Any] | None,
) -> BoundaryDenial | None:
    """Reject/strip client authority claims. Unknown top-level authority keys fail closed."""

    if body is None:
        ctx.raw_body = None
        ctx.params = {}
        return None

    if not isinstance(body, dict):
        return BoundaryDenial(
            code="VALIDATION_FAILED",
            message="JSON body must be an object",
            http_status=400,
            component="validation",
        )

    stripped: list[str] = []
    clean: dict[str, Any] = {}
    for key, value in body.items():
        if key in FORBIDDEN_CLIENT_AUTHORITY_KEYS:
            stripped.append(key)
            continue
        # Nested forged approval objects
        if key == "approval" and isinstance(value, dict):
            if any(k in value for k in ("status", "decision", "approved", "minted")):
                return BoundaryDenial(
                    code="FORBIDDEN_CLIENT_AUTHORITY",
                    message="Client-minted approval objects are not accepted",
                    http_status=400,
                    component="validation",
                    details={"field": "approval"},
                )
        clean[key] = value

    if stripped:
        # Fail closed: do not silently ignore authority smuggling.
        return BoundaryDenial(
            code="FORBIDDEN_CLIENT_AUTHORITY",
            message=(
                "Request included client-supplied authority fields. "
                "AgentReady does not trust agent claims of permission, policy, or tenant binding."
            ),
            http_status=400,
            component="validation",
            details={"rejected_keys": stripped},
        )

    ctx.raw_body = clean
    # Convention: action params live under "params" or are the body itself.
    params = clean.get("params")
    if params is None:
        ctx.params = {k: v for k, v in clean.items() if k != "params"}
    elif isinstance(params, dict):
        # Nested authority smuggling
        nested_bad = [k for k in params if k in FORBIDDEN_CLIENT_AUTHORITY_KEYS]
        if nested_bad:
            return BoundaryDenial(
                code="FORBIDDEN_CLIENT_AUTHORITY",
                message="params must not include authority fields",
                http_status=400,
                component="validation",
                details={"rejected_keys": nested_bad},
            )
        ctx.params = params
    else:
        return BoundaryDenial(
            code="VALIDATION_FAILED",
            message="params must be an object when present",
            http_status=400,
            component="validation",
        )
    return None


def validate_result_payload(payload: dict[str, Any]) -> BoundaryDenial | None:
    if not isinstance(payload, dict):
        return BoundaryDenial(
            code="RESULT_VALIDATION_FAILED",
            message="Execution result must be an object",
            http_status=500,
            component="result_validation",
        )
    # Execution must never claim policy/authz in result as platform authority.
    bad = [k for k in payload if k in FORBIDDEN_RESULT_AUTHORITY_KEYS]
    if bad:
        return BoundaryDenial(
            code="RESULT_VALIDATION_FAILED",
            message="Execution result contained forbidden authority-shaped fields",
            http_status=500,
            component="result_validation",
            details={"rejected_keys": bad},
        )
    return None
