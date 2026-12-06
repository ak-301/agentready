"""Unit tests — AuthZ grants and Policy decisions."""

from uuid import uuid4

import pytest

from agentready_policy.authz import AuthorizationDenial, GrantAuthorizer
from agentready_policy.engine import InMemoryPolicyRuleStore, PlatformPolicyEngine
from agentready_policy.grants import GrantEffect, InMemoryGrantStore
from agentready_policy.logging import DecisionLog
from agentready_policy.types import PolicyDecision


ORG = uuid4()
AGENT = uuid4()


def test_authz_denies_without_grant() -> None:
    log = DecisionLog()
    authz = GrantAuthorizer(InMemoryGrantStore(), log)
    with pytest.raises(AuthorizationDenial) as ei:
        authz.authorize(
            request_id="r1",
            organization_id=ORG,
            agent_id=AGENT,
            action_name="list_services",
        )
    assert ei.value.code == "PERMISSION_DENIED"
    assert log.records[-1].kind == "authz"
    assert log.records[-1].outcome == "denied"


def test_authz_allows_with_grant_and_logs() -> None:
    store = InMemoryGrantStore()
    store.upsert(
        organization_id=ORG,
        agent_id=AGENT,
        action_name="list_services",
        effect=GrantEffect.ALLOW,
    )
    log = DecisionLog()
    GrantAuthorizer(store, log).authorize(
        request_id="r2",
        organization_id=ORG,
        agent_id=AGENT,
        action_name="list_services",
    )
    assert log.records[-1].outcome == "granted"


def test_explicit_deny_grant() -> None:
    store = InMemoryGrantStore()
    store.upsert(
        organization_id=ORG,
        agent_id=AGENT,
        action_name="list_services",
        effect=GrantEffect.DENY,
    )
    with pytest.raises(AuthorizationDenial):
        GrantAuthorizer(store, DecisionLog()).authorize(
            request_id="r3",
            organization_id=ORG,
            agent_id=AGENT,
            action_name="list_services",
        )


def test_policy_book_requires_approval() -> None:
    log = DecisionLog()
    engine = PlatformPolicyEngine(log)
    d = engine.evaluate(
        request_id="r4",
        organization_id=ORG,
        agent_id=AGENT,
        action_name="book_appointment",
    )
    assert d is PolicyDecision.REQUIRES_APPROVAL
    assert log.records[-1].kind == "policy"
    assert log.records[-1].outcome == "REQUIRES_APPROVAL"


def test_policy_reads_allow() -> None:
    engine = PlatformPolicyEngine(DecisionLog())
    assert (
        engine.evaluate(
            request_id="r5",
            organization_id=ORG,
            agent_id=AGENT,
            action_name="list_services",
        )
        is PolicyDecision.ALLOW
    )


def test_policy_unknown_denies() -> None:
    log = DecisionLog()
    d = PlatformPolicyEngine(log).evaluate(
        request_id="r6",
        organization_id=ORG,
        agent_id=AGENT,
        action_name="charge_card",
    )
    assert d is PolicyDecision.DENY
    assert log.records[-1].code in {"HIGH_RISK_DENIED", "NO_DEFAULT_POLICY"}


def test_policy_override_rule() -> None:
    rules = InMemoryPolicyRuleStore()
    rules.add(
        organization_id=ORG,
        action_name="list_services",
        decision=PolicyDecision.DENY,
        priority=200,
    )
    d = PlatformPolicyEngine(DecisionLog(), rules).evaluate(
        request_id="r7",
        organization_id=ORG,
        agent_id=AGENT,
        action_name="list_services",
    )
    assert d is PolicyDecision.DENY


def test_engines_have_no_llm_or_authn_apis() -> None:
    engine = PlatformPolicyEngine(DecisionLog())
    authz = GrantAuthorizer(InMemoryGrantStore(), DecisionLog())
    for obj in (engine, authz):
        assert not hasattr(obj, "authenticate")
        assert not hasattr(obj, "ask_llm")
        assert not hasattr(obj, "complete_prompt")
