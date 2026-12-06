# 2026-08-08 — Architecture Review Gate (Non-Negotiable Principles)

- **Stage:** 5 review gate (pre–Stage 6)
- **Date:** 2026-08-08
- **Reason:** Verify and harden architecture docs against twelve non-negotiable product/architecture principles before any runtime product code

## Changes

- Added Volume 06 `009_Non_Negotiable_Principles.md` (explicit principle → representation map)
- Clarified control-platform identity vs demo booking workflow across overview, logical/physical architecture, components, data flows, sequences, trust boundaries
- Separated AuthN / AuthZ / Policy / Approval / Execution / Audit in logical model and sequences
- Renamed planned `demo-salon` paths to `demo-business` (genericity)
- Strengthened tenant isolation and fail-safe wording
- Clarified AAS above transports; REST as first binding only (ADR-016, Volume 08)
- Strengthened ADR-014: service extraction without rewriting core domain model
- Data architecture overview: control-plane vs `demo_*` schema separation

## Architecture impact

Removes ambiguity that could cause Stage 6+ to treat AgentReady as a booking app, hard-code salon/booking in core, conflate LLM with authz, or couple human site uptime to the control plane

## Security impact

Reaffirms untrusted agents, LLM-must-not-authorize, separate enforcement concerns, trust boundaries, tenant isolation

## Migration required

None (documentation only; no runtime product code)
