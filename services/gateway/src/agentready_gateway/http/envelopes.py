"""AAS response envelopes."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from agentready_gateway.http.errors import ErrorBody


class PolicyBlock(BaseModel):
    decision: str | None = None


class Envelope(BaseModel):
    request_id: str
    correlation_id: str
    aas_version: str
    result: dict[str, Any] | None = None
    error: ErrorBody | None = None
    policy: PolicyBlock = Field(default_factory=PolicyBlock)
    meta: dict[str, Any] = Field(default_factory=dict)


def success_envelope(
    *,
    request_id: str,
    correlation_id: str,
    aas_version: str,
    result: dict[str, Any],
    policy_decision: str | None,
    meta: dict[str, Any] | None = None,
) -> Envelope:
    return Envelope(
        request_id=request_id,
        correlation_id=correlation_id,
        aas_version=aas_version,
        result=result,
        error=None,
        policy=PolicyBlock(decision=policy_decision),
        meta=meta or {},
    )


def error_envelope(
    *,
    request_id: str,
    correlation_id: str,
    aas_version: str,
    error: ErrorBody,
    policy_decision: str | None = None,
    meta: dict[str, Any] | None = None,
) -> Envelope:
    return Envelope(
        request_id=request_id,
        correlation_id=correlation_id,
        aas_version=aas_version,
        result=None,
        error=error,
        policy=PolicyBlock(decision=policy_decision),
        meta=meta or {},
    )
