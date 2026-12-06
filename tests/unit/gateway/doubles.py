"""Shared test doubles — clearly test-only, not production AuthN/AuthZ."""

from __future__ import annotations

from uuid import UUID

from agentready_gateway.boundaries.protocols import ExecutionResult
from agentready_gateway.domain.types import BoundaryDenial, PipelineContext, PolicyDecision, Principal


class StaticAuthenticator:
    def __init__(self, organization_id: UUID, agent_id: str = "agent_test") -> None:
        self._organization_id = organization_id
        self._agent_id = agent_id

    def authenticate(self, ctx: PipelineContext) -> Principal | BoundaryDenial:
        auth = ctx.raw_headers.get("authorization")
        if not auth:
            return BoundaryDenial(
                code="UNAUTHENTICATED",
                message="Missing Authorization header",
                http_status=401,
                component="authn",
            )
        return Principal(agent_id=self._agent_id, organization_id=self._organization_id)


class AllowAuthorizer:
    def authorize(self, ctx: PipelineContext) -> None | BoundaryDenial:
        return None


class AllowPolicy:
    def __init__(self, decision: PolicyDecision = PolicyDecision.ALLOW) -> None:
        self._decision = decision

    def evaluate(self, ctx: PipelineContext) -> PolicyDecision | BoundaryDenial:
        return self._decision


class AllowApproval:
    def evaluate(self, ctx: PipelineContext) -> None | BoundaryDenial:
        return None


class StubExecution:
    def __init__(self, payload: dict | None = None) -> None:
        self._payload = payload or {"ok": True, "source": "test_stub_execution"}

    def execute(self, ctx: PipelineContext) -> ExecutionResult | BoundaryDenial:
        return ExecutionResult(payload=dict(self._payload), side_effect_committed=False)
