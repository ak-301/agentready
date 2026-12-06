# Stage Completion Record

## Stage

Stage 07 — Capability Registry

## Date

2026-08-08

## Objective

Allow agents to discover business capabilities via a generic, tenant-scoped registry that describes actions without authorizing them. Appointment booking remains the first demonstration workflow only.

## Implemented

- `agentready_registry` package (models, MVP profile, in-memory service, discovery builder)
- Registration model: capability/action with schemas, required_permissions, risk, version, status, organization ownership
- Gateway integration: resolve actions via registry; `RegistryDiscoveryHandoff` for `get_discovery` / `list_capabilities`
- HTTP: `GET /v1/businesses/{id}/discovery`, `GET /v1/businesses/{id}/capabilities`
- Fail closed: unprovisioned org, disabled capabilities, default AuthN still 501
- ADR-019; Volume 10; AAS notes; tests

## Architecture Changes

- Live resolution source = Capability Registry (ADR-019)
- Registry explicitly separated from AuthZ/Policy/Approval/Execution

## API Changes

- Capabilities list endpoint; richer discovery payload from registry

## Database Changes

None (in-memory)

## Security Changes

- Discovery notices; no authz in registry; tenant isolation tests; disabled capabilities not resolvable

## Tests

- Unit: registry + updated gateway pipeline
- Integration: discovery/capabilities HTTP; cross-tenant mismatch
- Security: hints ≠ grants; disabled capability; authority smuggling (prior)
- **35 passed**

## Performance Notes

In-memory only; no capacity claims.

## Known Limitations

- Not durable
- Discovery not yet filtered by agent grants (AuthZ future)
- Non-discovery actions still fail closed at execution (Stage 8)
- Orgs must be explicitly provisioned

## Open Questions

See CURRENT_STATE §7

## Decisions Made

- ADR-019

## Future Work

Stage 8 — Action Engine (do not start until approved)

## Files Changed

- `services/capability-registry/**`
- `services/gateway/**` (registry adapter, container, pipeline, routes)
- `tests/**/registry/**`, updated gateway tests
- Bible V00, V05, V10, V39, V40

## Bible Volumes Updated

V00, V05, V10, V39, V40

## Completeness Checklist

[x] Code implemented
[x] Tests written
[x] Tests passed
[x] Integration tests passed where applicable
[x] Security reviewed for this stage
[x] Performance considered
[x] API documentation updated
[x] Architecture documentation updated
[x] Data documentation updated (N/A beyond in-memory note)
[x] Bible updated
[x] Decision log updated
[x] Change log updated
[x] Known limitations recorded
[x] TODOs recorded
[x] Open questions recorded
[x] CURRENT_STATE.md updated
[x] Repository clean/understood
[x] Stage completion report generated

## Status

COMPLETE

## Stop Line

Stage 7 COMPLETE. Awaiting review before Stage 8.
