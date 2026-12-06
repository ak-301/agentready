"""Business adapter protocol — side effects only after Action Engine invokes."""

from __future__ import annotations

from typing import Any, Protocol, runtime_checkable
from uuid import UUID


@runtime_checkable
class BusinessAdapter(Protocol):
    """Maps generic action names to a concrete backend. Not an authorizer."""

    def invoke(
        self,
        *,
        organization_id: UUID,
        action_name: str,
        params: dict[str, Any],
        approval_id: str | None,
        agent_id: str | None = None,
        request_id: str | None = None,
    ) -> dict[str, Any]: ...
