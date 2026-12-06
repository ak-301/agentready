"""Compose helpers: shared domain for dual-interface Stage 12 demos."""

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID

from agentready_demo_domain.store import DemoDomainStore
from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import GatewayContainer, build_container
from agentready_registry.service import InMemoryCapabilityRegistry
from demo_business_site.app import create_human_site
from fastapi import FastAPI


@dataclass(slots=True)
class DemoPair:
    organization_id: UUID
    domain: DemoDomainStore
    human_app: FastAPI
    container: GatewayContainer
    gateway_app: FastAPI
    agent_token: str
    agent_id: str


def provision_demo_pair(
    *,
    organization_id: UUID | None = None,
    domain: DemoDomainStore | None = None,
) -> DemoPair:
    """
    Build human site + gateway sharing one DemoDomainStore.

    Processes remain logically independent: human routes never call the gateway.
    Sharing the store proves both interfaces can address the same business SoR.
    """
    org = organization_id or UUID("00000000-0000-4000-8000-000000000012")
    store = domain or DemoDomainStore()
    store.ensure_seeded(org)

    human = create_human_site(organization_id=org, domain=store)

    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg, demo_domain=store)
    assert container.credential_store and container.grant_store
    agent = container.credential_store.register_agent(organization_id=org, name="demo-agent")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.grant_mvp_profile(organization_id=org, agent_id=agent.id)
    gateway = create_app(container)
    return DemoPair(
        organization_id=org,
        domain=store,
        human_app=human,
        container=container,
        gateway_app=gateway,
        agent_token=issued.token,
        agent_id=str(agent.id),
    )
