# Capability Registry — Overview

**Status:** Stage 7 implemented  
**Identity:** Part of the AgentReady **control/accessibility** platform — **not** a booking or salon registry

## Role

The Capability Registry answers: *what capabilities and actions exist for this business/tenant, with what schemas, required permissions, risk class, version, and availability?*

It does **not** answer: *may this agent execute this action?* That remains AuthZ + Policy (+ Approval when required) + Execution — separate boundaries.

## Model (conceptual)

| Concept | Contents |
|---------|----------|
| Capability | name, description, interface_version, status, organization_id, actions |
| Action | name, schemas (in/out), required_permissions, risk_level, access_level, default_policy_hint, version, status, requires_approval_boundary |
| Tenant ownership | All registrations scoped by `organization_id` |

## MVP profile

`provision_mvp_profile(organization_id)` loads AAS v0.1 demo-workflow capabilities:

- `discovery`, `services`, `availability`, `booking`

`booking` is the **first demonstration workflow** only (ADR-007 / AAS conformance). The registry types remain capability/action generic.

## Runtime

- Package: `agentready_registry`
- Default store: in-memory (not durable; DB persistence later)
- Gateway resolves actions via registry; Stage 7 handoff serves `get_discovery` / `list_capabilities` only
