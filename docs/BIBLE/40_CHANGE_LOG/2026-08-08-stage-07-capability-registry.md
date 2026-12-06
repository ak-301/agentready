# 2026-08-08 — Stage 07 Capability Registry

- **Stage:** 7
- **Date:** 2026-08-08
- **Reason:** Generic tenant-scoped capability/action registry for discovery; descriptive only

## Changes

- Package `agentready_registry` under `services/capability-registry`
- Registration model: capabilities/actions with schemas, permissions, risk, version, status, tenant ownership
- MVP AAS profile provisioner (demo workflow includes `booking` as conformance only)
- Gateway resolves actions via registry; discovery/list_capabilities handoff
- Routes: `GET .../discovery`, `GET .../capabilities`
- ADR-019; Volume 10; AAS discovery/capabilities notes
- Tests: registry unit + gateway/registry integration/security

## Architecture impact

Action resolution and discovery no longer depend on a static gateway-only catalog for live paths

## Security impact

Registry does not authorize; discovery notices; tenant isolation; unprovisioned/disabled fail closed

## Migration required

None (in-memory; Postgres later)
