# ADR-019 — Capability Registry as Descriptive Catalog (No AuthZ)

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-012, ADR-014, ADR-018, Stage 7, AAS v0.1

## Context

Agents need discovery of capabilities/actions with schemas, permissions metadata, risk, versioning, and tenant ownership. Folding authorization into the registry would collapse separate concerns and encourage treating discovery hints as grants.

## Decision

1. Implement `agentready_registry` as an in-process Capability Registry module (modular monolith).
2. Registry is **descriptive only**: capabilities, actions, schemas, required_permissions, risk_level, policy hints, status, versioning, organization ownership.
3. Registry MUST NOT implement AuthN, AuthZ, Policy, Approval, or Execution decisions.
4. Gateway resolves actions via the registry; Stage 7 execution handoff serves only `get_discovery` / `list_capabilities`.
5. MVP seeding uses AAS v0.1 demo-workflow profile (`booking` included as demonstration capability name only — not a salon registry).
6. Unprovisioned tenants fail closed (`ORGANIZATION_NOT_PROVISIONED`).

## Consequences

- Clear seam for Stage 8 Action Engine and Stage 9–11 security services
- Discovery documents carry explicit notices that hints are not authorization
- Persistence can move to Postgres later without changing the descriptive model

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| AuthZ inside registry | Violates separate concerns / ADR-012 |
| Global non-tenant catalog | Breaks tenant isolation |
| Salon-specific registry schema | Violates control-platform genericity |

## Revisit if

Grant-filtered discovery is required once AuthZ exists — filter in gateway/AuthZ layer using registry metadata, without moving allow/deny into the registry.
