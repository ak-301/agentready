"""Gateway adapter over Capability Registry (resolution + discovery reads)."""

from __future__ import annotations

from typing import TYPE_CHECKING
from uuid import UUID

from agentready_gateway.boundaries.protocols import ExecutionResult
from agentready_gateway.domain.types import AccessLevel, ActionDescriptor, BoundaryDenial, PipelineContext

if TYPE_CHECKING:
    from agentready_registry.service import CapabilityRegistry


def action_definition_to_descriptor(action) -> ActionDescriptor:
    return ActionDescriptor(
        name=action.name,
        capability=action.capability_name,
        access_level=AccessLevel(int(action.access_level)),
        requires_approval_boundary=action.requires_approval_boundary,
    )


def resolve_action_via_registry(
    registry: CapabilityRegistry,
    ctx: PipelineContext,
) -> ActionDescriptor | BoundaryDenial:
    if not ctx.action_name:
        return BoundaryDenial(
            code="VALIDATION_FAILED",
            message="action_name is required",
            http_status=400,
            component="validation",
        )

    state = registry.get_organization_state(ctx.business_id)
    if not state.provisioned:
        return BoundaryDenial(
            code="ORGANIZATION_NOT_PROVISIONED",
            message="No capabilities registered for this business",
            http_status=404,
            component="capability_registry",
            details={"organization_id": str(ctx.business_id), "fail_closed": True},
        )

    action = registry.resolve_action(ctx.business_id, ctx.action_name, require_enabled=True)
    if action is None:
        return BoundaryDenial(
            code="ACTION_NOT_FOUND",
            message=f"Unknown or disabled action '{ctx.action_name}'",
            http_status=404,
            component="capability_registry",
            details={"action_name": ctx.action_name},
        )
    # Tenant defense
    if action.organization_id != ctx.business_id:
        return BoundaryDenial(
            code="TENANT_MISMATCH",
            message="Action tenant does not match business_id",
            http_status=403,
            component="capability_registry",
            details={"fail_closed": True},
        )
    return action_definition_to_descriptor(action)


class RegistryDiscoveryHandoff:
    """
    Stage 7 read handoff for discovery/list_capabilities only.

    This is NOT the Action Engine and MUST NOT execute booking or other side effects.
    Other actions fail closed at the execution boundary.
    """

    DISCOVERY_ACTIONS = frozenset({"get_discovery", "list_capabilities"})

    def __init__(self, registry: CapabilityRegistry) -> None:
        self._registry = registry

    def execute(self, ctx: PipelineContext) -> ExecutionResult | BoundaryDenial:
        name = ctx.action_name
        if name not in self.DISCOVERY_ACTIONS:
            return BoundaryDenial(
                code="COMPONENT_NOT_IMPLEMENTED",
                message=(
                    "Action execution is not implemented. "
                    "Capability Registry only serves discovery/list_capabilities reads in Stage 7."
                ),
                http_status=501,
                component="execution",
                details={"stage": 7, "fail_closed": True, "action_name": name},
            )

        if not self._registry.get_organization_state(ctx.business_id).provisioned:
            return BoundaryDenial(
                code="ORGANIZATION_NOT_PROVISIONED",
                message="No capabilities registered for this business",
                http_status=404,
                component="capability_registry",
            )

        if name == "get_discovery":
            payload = self._registry.build_discovery_document(ctx.business_id)
            return ExecutionResult(payload=payload, side_effect_committed=False)

        from agentready_registry.service import list_capability_summaries

        payload = list_capability_summaries(self._registry, ctx.business_id)
        return ExecutionResult(payload=payload, side_effect_committed=False)


def ensure_org_uuid(value: UUID | str) -> UUID:
    return value if isinstance(value, UUID) else UUID(str(value))
