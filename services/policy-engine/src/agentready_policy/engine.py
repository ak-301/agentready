"""Policy engine — ALLOW / DENY / REQUIRES_APPROVAL. Platform code, never LLM."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

from agentready_policy.logging import DecisionLog, DecisionRecord
from agentready_policy.types import PolicyDecision

# High-risk actions absent/denied in MVP profile (AAS).
_HIGH_RISK_PREFIXES = (
    "payment",
    "charge",
    "refund",
    "delete_account",
    "transfer_funds",
    "export_all_pii",
)

# Code defaults when no override rule exists (Volume 07 / AAS MVP).
_DEFAULT_DECISIONS: dict[str, PolicyDecision] = {
    "get_discovery": PolicyDecision.ALLOW,
    "list_capabilities": PolicyDecision.ALLOW,
    "list_services": PolicyDecision.ALLOW,
    "search_services": PolicyDecision.ALLOW,
    "get_service": PolicyDecision.ALLOW,
    "check_availability": PolicyDecision.ALLOW,
    "prepare_booking": PolicyDecision.ALLOW,
    "book_appointment": PolicyDecision.REQUIRES_APPROVAL,
}


@dataclass(slots=True)
class PolicyRule:
    id: UUID
    organization_id: UUID
    action_name: str
    decision: PolicyDecision
    priority: int


class InMemoryPolicyRuleStore:
    def __init__(self) -> None:
        self._rules: list[PolicyRule] = []

    def add(
        self,
        *,
        organization_id: UUID,
        action_name: str,
        decision: PolicyDecision,
        priority: int = 100,
    ) -> PolicyRule:
        rule = PolicyRule(
            id=uuid4(),
            organization_id=organization_id,
            action_name=action_name,
            decision=decision,
            priority=priority,
        )
        self._rules.append(rule)
        return rule

    def matching(self, *, organization_id: UUID, action_name: str) -> list[PolicyRule]:
        return [
            r
            for r in self._rules
            if r.organization_id == organization_id and r.action_name == action_name
        ]


class PlatformPolicyEngine:
    """
    Server-side policy evaluation only.

    MUST NOT trust client policy fields. MUST NOT use an LLM.
    On uncertainty → DENY (fail closed).
    """

    def __init__(
        self,
        decision_log: DecisionLog,
        rules: InMemoryPolicyRuleStore | None = None,
    ) -> None:
        self._log = decision_log
        self._rules = rules or InMemoryPolicyRuleStore()

    def evaluate(
        self,
        *,
        request_id: str,
        organization_id: UUID,
        agent_id: UUID | None,
        action_name: str | None,
    ) -> PolicyDecision:
        if not action_name:
            return self._finish(
                request_id,
                organization_id,
                agent_id,
                None,
                PolicyDecision.DENY,
                "UNKNOWN_ACTION",
                "Missing action_name — fail closed",
            )

        lowered = action_name.lower()
        if any(lowered.startswith(p) or p in lowered for p in _HIGH_RISK_PREFIXES):
            return self._finish(
                request_id,
                organization_id,
                agent_id,
                action_name,
                PolicyDecision.DENY,
                "HIGH_RISK_DENIED",
                "High-risk actions are denied in MVP profile",
            )

        overrides = self._rules.matching(
            organization_id=organization_id, action_name=action_name
        )
        if overrides:
            best = max(overrides, key=lambda r: r.priority)
            return self._finish(
                request_id,
                organization_id,
                agent_id,
                action_name,
                best.decision,
                "POLICY_RULE",
                f"Override rule priority={best.priority}",
            )

        default = _DEFAULT_DECISIONS.get(action_name)
        if default is None:
            return self._finish(
                request_id,
                organization_id,
                agent_id,
                action_name,
                PolicyDecision.DENY,
                "NO_DEFAULT_POLICY",
                "No default policy for action — fail closed",
            )

        return self._finish(
            request_id,
            organization_id,
            agent_id,
            action_name,
            default,
            "DEFAULT_POLICY",
            "AAS MVP code default",
        )

    def _finish(
        self,
        request_id: str,
        organization_id: UUID,
        agent_id: UUID | None,
        action_name: str | None,
        decision: PolicyDecision,
        code: str,
        reason: str,
    ) -> PolicyDecision:
        self._log.record(
            DecisionRecord(
                kind="policy",
                request_id=request_id,
                organization_id=str(organization_id),
                agent_id=str(agent_id) if agent_id else None,
                action_name=action_name,
                outcome=decision.value,
                code=code,
                details={"reason": reason, "fail_closed": decision is PolicyDecision.DENY},
            )
        )
        return decision
