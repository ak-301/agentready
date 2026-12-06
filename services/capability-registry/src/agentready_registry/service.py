"""Capability Registry service — descriptive catalog only (no AuthZ/Policy/Approval/Execute)."""

from __future__ import annotations

from dataclasses import replace
from typing import Protocol, runtime_checkable
from uuid import UUID

from agentready_registry.models import (
    ActionDefinition,
    AvailabilityStatus,
    CapabilityDefinition,
    OrganizationRegistryState,
)
from agentready_registry.profiles import MVP_PROFILE_ID, build_mvp_capabilities


class RegistryError(Exception):
    """Base registry error."""


class TenantIsolationError(RegistryError):
    """Raised when a caller attempts cross-tenant mutation/read without org scope."""


@runtime_checkable
class CapabilityRegistry(Protocol):
    def get_organization_state(self, organization_id: UUID) -> OrganizationRegistryState: ...

    def provision_mvp_profile(self, organization_id: UUID) -> None: ...

    def list_capabilities(
        self,
        organization_id: UUID,
        *,
        include_disabled: bool = False,
    ) -> tuple[CapabilityDefinition, ...]: ...

    def get_capability(
        self,
        organization_id: UUID,
        capability_name: str,
    ) -> CapabilityDefinition | None: ...

    def set_capability_status(
        self,
        organization_id: UUID,
        capability_name: str,
        status: AvailabilityStatus,
    ) -> CapabilityDefinition: ...

    def resolve_action(
        self,
        organization_id: UUID,
        action_name: str,
        *,
        require_enabled: bool = True,
    ) -> ActionDefinition | None: ...

    def build_discovery_document(self, organization_id: UUID) -> dict: ...


class InMemoryCapabilityRegistry:
    """Process-local registry. Tenant-scoped. Does not decide agent permissions."""

    def __init__(self) -> None:
        # organization_id -> capability_name -> CapabilityDefinition
        self._capabilities: dict[UUID, dict[str, CapabilityDefinition]] = {}
        self._orgs: dict[UUID, OrganizationRegistryState] = {}

    def get_organization_state(self, organization_id: UUID) -> OrganizationRegistryState:
        return self._orgs.get(
            organization_id,
            OrganizationRegistryState(organization_id=organization_id, provisioned=False),
        )

    def provision_mvp_profile(self, organization_id: UUID) -> None:
        caps = {c.name: c for c in build_mvp_capabilities(organization_id)}
        self._capabilities[organization_id] = caps
        self._orgs[organization_id] = OrganizationRegistryState(
            organization_id=organization_id,
            provisioned=True,
            aas_profile=MVP_PROFILE_ID,
        )

    def register_capability(self, capability: CapabilityDefinition) -> None:
        """Register or replace a capability for its owning tenant."""
        org = capability.organization_id
        for action in capability.actions:
            if action.organization_id != org:
                raise TenantIsolationError("Action organization_id must match capability")
            if action.capability_name != capability.name:
                raise RegistryError("Action capability_name must match parent capability")
        bucket = self._capabilities.setdefault(org, {})
        bucket[capability.name] = capability
        if org not in self._orgs:
            self._orgs[org] = OrganizationRegistryState(
                organization_id=org,
                provisioned=True,
                aas_profile=None,
            )

    def list_capabilities(
        self,
        organization_id: UUID,
        *,
        include_disabled: bool = False,
    ) -> tuple[CapabilityDefinition, ...]:
        bucket = self._capabilities.get(organization_id, {})
        items = list(bucket.values())
        if not include_disabled:
            items = [c for c in items if c.status is AvailabilityStatus.ENABLED]
        return tuple(sorted(items, key=lambda c: c.name))

    def get_capability(
        self,
        organization_id: UUID,
        capability_name: str,
    ) -> CapabilityDefinition | None:
        return self._capabilities.get(organization_id, {}).get(capability_name)

    def set_capability_status(
        self,
        organization_id: UUID,
        capability_name: str,
        status: AvailabilityStatus,
    ) -> CapabilityDefinition:
        cap = self.get_capability(organization_id, capability_name)
        if cap is None:
            raise RegistryError(f"Unknown capability '{capability_name}' for tenant")
        # Propagate status to actions for fail-closed resolution.
        new_actions = tuple(replace(a, status=status) for a in cap.actions)
        updated = replace(cap, status=status, actions=new_actions)
        self._capabilities[organization_id][capability_name] = updated
        return updated

    def resolve_action(
        self,
        organization_id: UUID,
        action_name: str,
        *,
        require_enabled: bool = True,
    ) -> ActionDefinition | None:
        bucket = self._capabilities.get(organization_id, {})
        for cap in bucket.values():
            if require_enabled and cap.status is not AvailabilityStatus.ENABLED:
                continue
            for action in cap.actions:
                if action.name != action_name:
                    continue
                if require_enabled and action.status is not AvailabilityStatus.ENABLED:
                    return None
                # Defense: never return another tenant's action
                if action.organization_id != organization_id:
                    raise TenantIsolationError("Cross-tenant action leak prevented")
                return action
        return None

    def build_discovery_document(self, organization_id: UUID) -> dict:
        """Descriptive discovery document. Policy hints are NOT authorization."""
        state = self.get_organization_state(organization_id)
        capabilities_out: list[dict] = []
        for cap in self.list_capabilities(organization_id, include_disabled=True):
            enabled = cap.status is AvailabilityStatus.ENABLED
            actions_out = []
            if enabled:
                for action in cap.actions:
                    if action.status is not AvailabilityStatus.ENABLED:
                        continue
                    actions_out.append(_serialize_action(action))
            capabilities_out.append(
                {
                    "name": cap.name,
                    "description": cap.description,
                    "interface_version": cap.interface_version,
                    "status": cap.status.value,
                    "enabled": enabled,
                    "organization_id": str(cap.organization_id),
                    "actions": actions_out,
                }
            )

        return {
            "aas_version": "0.1",
            "interface_version": "0.1",
            "organization_id": str(organization_id),
            "provisioned": state.provisioned,
            "aas_profile": state.aas_profile,
            "capabilities": capabilities_out,
            "notices": [
                {
                    "code": "HINTS_ARE_NOT_AUTHORIZATION",
                    "message": (
                        "default_policy_hint and required_permissions describe requirements; "
                        "they do not grant permission. AgentReady evaluates AuthZ and Policy "
                        "separately. Agents are untrusted requesters."
                    ),
                },
                {
                    "code": "REGISTRY_DOES_NOT_AUTHORIZE",
                    "message": (
                        "The Capability Registry describes what exists. "
                        "It does not decide whether a particular agent may execute an action."
                    ),
                },
                {
                    "code": "DEMO_WORKFLOW_NOT_PRODUCT_IDENTITY",
                    "message": (
                        "Appointment booking capability (if present) is the first demonstration "
                        "workflow only. AgentReady is an accessibility/control platform."
                    ),
                },
            ],
        }


def _serialize_action(action: ActionDefinition) -> dict:
    return {
        "name": action.name,
        "description": action.description,
        "capability": action.capability_name,
        "access_level": int(action.access_level),
        "risk_level": action.risk_level.value,
        "required_permissions": list(action.required_permissions),
        "input_schema": action.input_schema,
        "output_schema": action.output_schema,
        "interface_version": action.interface_version,
        "status": action.status.value,
        "default_policy_hint": action.default_policy_hint.value,
        "requires_approval_boundary": action.requires_approval_boundary,
        # Explicit: these fields are metadata, not grants.
        "authorization": None,
        "policy_decision": None,
    }


def list_capability_summaries(registry: CapabilityRegistry, organization_id: UUID) -> dict:
    caps = registry.list_capabilities(organization_id, include_disabled=True)
    return {
        "organization_id": str(organization_id),
        "capabilities": [
            {
                "name": c.name,
                "description": c.description,
                "interface_version": c.interface_version,
                "status": c.status.value,
                "enabled": c.status is AvailabilityStatus.ENABLED,
                "action_count": len(c.actions),
            }
            for c in caps
        ],
        "notices": [
            {
                "code": "REGISTRY_DOES_NOT_AUTHORIZE",
                "message": "Capability list is descriptive only; AuthZ/Policy decide allowance.",
            }
        ],
    }
