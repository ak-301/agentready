"""AuthZ boundary — grant check only. Never evaluates policy outcomes."""

from __future__ import annotations

from uuid import UUID

from agentready_policy.grants import GrantEffect, InMemoryGrantStore
from agentready_policy.logging import DecisionLog, DecisionRecord


class AuthorizationDenial(Exception):
    def __init__(self, code: str, message: str, http_status: int = 403) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status


class GrantAuthorizer:
    """
    Answers: does this agent have a grant for this action in this tenant?

    MUST NOT: decide ALLOW/DENY/REQUIRES_APPROVAL policy, trust client grants,
    or treat AuthN as AuthZ.
    """

    def __init__(self, store: InMemoryGrantStore, decision_log: DecisionLog) -> None:
        self._store = store
        self._log = decision_log

    def authorize(
        self,
        *,
        request_id: str,
        organization_id: UUID,
        agent_id: UUID,
        action_name: str | None,
    ) -> None:
        if not action_name:
            self._deny(
                request_id,
                organization_id,
                agent_id,
                None,
                "PERMISSION_DENIED",
                "action_name required for authorization",
            )
        assert action_name is not None
        grant = self._store.get(
            organization_id=organization_id,
            agent_id=agent_id,
            action_name=action_name,
        )
        if grant is None:
            self._deny(
                request_id,
                organization_id,
                agent_id,
                action_name,
                "PERMISSION_DENIED",
                "No permission grant for this action",
            )
        assert grant is not None
        if grant.effect is GrantEffect.DENY:
            self._deny(
                request_id,
                organization_id,
                agent_id,
                action_name,
                "PERMISSION_DENIED",
                "Permission grant explicitly denies this action",
            )
        self._log.record(
            DecisionRecord(
                kind="authz",
                request_id=request_id,
                organization_id=str(organization_id),
                agent_id=str(agent_id),
                action_name=action_name,
                outcome="granted",
                code="PERMISSION_GRANTED",
                details={"effect": grant.effect.value},
            )
        )

    def _deny(
        self,
        request_id: str,
        organization_id: UUID,
        agent_id: UUID | None,
        action_name: str | None,
        code: str,
        message: str,
    ) -> None:
        self._log.record(
            DecisionRecord(
                kind="authz",
                request_id=request_id,
                organization_id=str(organization_id),
                agent_id=str(agent_id) if agent_id else None,
                action_name=action_name,
                outcome="denied",
                code=code,
                details={"fail_closed": True},
            )
        )
        raise AuthorizationDenial(code, message, http_status=403)
