"""Composition root for gateway dependencies."""

from __future__ import annotations

from dataclasses import dataclass

from agentready_action_engine.engine import build_demo_engine
from agentready_action_engine.gateway_handoff import ActionEngineHandoff
from agentready_approval.audit import make_approval_audit_hook
from agentready_approval.gateway_adapter import GatewayApprovalService
from agentready_approval.service import ApprovalLifecycle
from agentready_approval.store import InMemoryApprovalStore
from agentready_auth.authenticator import BearerTokenAuthenticator
from agentready_auth.gateway_adapter import GatewayBearerAuthenticator
from agentready_auth.nonce import NonceReplayGuard
from agentready_auth.store import InMemoryAgentCredentialStore
from agentready_demo_domain.store import DemoDomainStore
from agentready_gateway.boundaries.protocols import (
    ApprovalService,
    Authenticator,
    Authorizer,
    ConfigurableRateLimiter,
    ExecutionHandoff,
    InMemoryAuditWriter,
    PolicyEngine,
    RateLimiter,
)
from agentready_gateway.config import Settings, get_settings
from agentready_gateway.pipeline.runner import GatewayPipeline, PipelineDependencies
from agentready_policy.authz import GrantAuthorizer
from agentready_policy.engine import InMemoryPolicyRuleStore, PlatformPolicyEngine
from agentready_policy.gateway_adapters import GatewayGrantAuthorizer, GatewayPolicyEngine
from agentready_policy.grants import InMemoryGrantStore
from agentready_policy.logging import DecisionLog
from agentready_registry.service import CapabilityRegistry, InMemoryCapabilityRegistry


@dataclass(slots=True)
class GatewayContainer:
    settings: Settings
    pipeline: GatewayPipeline
    audit: InMemoryAuditWriter
    authenticator: Authenticator
    authorizer: Authorizer
    policy_engine: PolicyEngine
    approval_service: ApprovalService
    execution: ExecutionHandoff
    rate_limiter: RateLimiter
    registry: CapabilityRegistry
    demo_adapter: object | None = None
    credential_store: InMemoryAgentCredentialStore | None = None
    grant_store: InMemoryGrantStore | None = None
    policy_rules: InMemoryPolicyRuleStore | None = None
    decision_log: DecisionLog | None = None
    approval_store: InMemoryApprovalStore | None = None
    approval_lifecycle: ApprovalLifecycle | None = None
    demo_domain: DemoDomainStore | None = None


def build_container(
    settings: Settings | None = None,
    *,
    authenticator: Authenticator | None = None,
    authorizer: Authorizer | None = None,
    policy_engine: PolicyEngine | None = None,
    approval_service: ApprovalService | None = None,
    execution: ExecutionHandoff | None = None,
    audit: InMemoryAuditWriter | None = None,
    rate_limiter: RateLimiter | None = None,
    registry: CapabilityRegistry | None = None,
    demo_adapter: object | None = None,
    credential_store: InMemoryAgentCredentialStore | None = None,
    grant_store: InMemoryGrantStore | None = None,
    policy_rules: InMemoryPolicyRuleStore | None = None,
    decision_log: DecisionLog | None = None,
    approval_store: InMemoryApprovalStore | None = None,
    approval_lifecycle: ApprovalLifecycle | None = None,
    demo_domain: DemoDomainStore | None = None,
) -> GatewayContainer:
    """
    Default: real AuthN + AuthZ + Policy + Approval Service + demo domain adapter.
    """

    settings = settings or get_settings()
    audit_writer = audit or InMemoryAuditWriter()
    store = credential_store or InMemoryAgentCredentialStore()
    grants = grant_store or InMemoryGrantStore()
    rules = policy_rules or InMemoryPolicyRuleStore()
    dlog = decision_log or DecisionLog()
    apr_store = approval_store or InMemoryApprovalStore()
    domain = demo_domain or DemoDomainStore()

    if authenticator is None:
        authn = GatewayBearerAuthenticator(
            BearerTokenAuthenticator(
                store,
                nonce_guard=NonceReplayGuard(),
                require_nonce=True,
            )
        )
    else:
        authn = authenticator

    if authorizer is None:
        authz = GatewayGrantAuthorizer(GrantAuthorizer(grants, dlog))
    else:
        authz = authorizer

    if policy_engine is None:
        policy = GatewayPolicyEngine(PlatformPolicyEngine(dlog, rules))
    else:
        policy = policy_engine

    lifecycle = approval_lifecycle or ApprovalLifecycle(
        apr_store,
        decision_log=dlog,
        audit_hook=make_approval_audit_hook(audit_writer),
    )
    approval = approval_service or GatewayApprovalService(lifecycle)
    reg = registry or InMemoryCapabilityRegistry()

    engine, adapter = build_demo_engine(
        registry=reg, approval_lifecycle=lifecycle, domain=domain
    )
    if demo_adapter is not None:
        adapter = demo_adapter  # type: ignore[assignment]
        engine._adapter = adapter  # noqa: SLF001 — test seam
    exec_handoff = execution or ActionEngineHandoff(engine, reg)

    limiter = rate_limiter or ConfigurableRateLimiter(
        per_minute=settings.rate_limit_per_minute,
        enforced=settings.rate_limit_enforced,
    )

    deps = PipelineDependencies(
        authenticator=authn,
        authorizer=authz,
        policy_engine=policy,
        approval_service=approval,
        execution=exec_handoff,
        audit=audit_writer,
        rate_limiter=limiter,
        aas_version=settings.aas_version,
        registry=reg,
    )
    return GatewayContainer(
        settings=settings,
        pipeline=GatewayPipeline(deps),
        audit=audit_writer,
        authenticator=authn,
        authorizer=authz,
        policy_engine=policy,
        approval_service=approval,
        execution=exec_handoff,
        rate_limiter=limiter,
        registry=reg,
        demo_adapter=adapter,
        credential_store=store,
        grant_store=grants,
        policy_rules=rules,
        decision_log=dlog,
        approval_store=apr_store,
        approval_lifecycle=lifecycle,
        demo_domain=domain,
    )
