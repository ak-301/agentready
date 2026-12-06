# ADR-028 — No Kubernetes in Stage 20 Infrastructure Slice

- **Status:** Accepted
- **Date:** 2026-12-06
- **Related:** Stage 20

## Decision

Ship Docker Compose + CI for demo/staging paths. **Do not** introduce Kubernetes in Stage 20.

## Why

Avoid prestige infrastructure before durable data plane, Approver UX, and real tenants exist.

## Consequences

Compose-based local/staging; revisit orchestration only with ADR when multi-node durability is real.
