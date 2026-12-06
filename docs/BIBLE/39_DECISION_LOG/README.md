# Decision Log (ADRs)

## Rules

1. Every non-trivial architecture/product decision gets an ADR
2. Never edit history to rewrite rationale; supersede instead
3. Filename: `ADR-XXX-short-slug.md`
4. Status: Proposed | Accepted | Superseded | Deprecated
5. Link supersession both ways
6. Write the comparison **before** the ADR

## Template

Use [`../../TEMPLATES/ADR_TEMPLATE.md`](../../TEMPLATES/ADR_TEMPLATE.md)

## Index

| ADR | Title | Status |
|-----|-------|--------|
| [ADR-001](./ADR-001-additive-agent-layer.md) | Additive agent layer | Accepted |
| [ADR-002](./ADR-002-mvp-appointment-booking.md) | Early booking note | Superseded → 006 → 007 |
| [ADR-003](./ADR-003-protocol-agnostic-core.md) | Protocol-agnostic core | Accepted |
| [ADR-004](./ADR-004-bible-growth-policy.md) | Documentation growth policy | Accepted |
| [ADR-005](./ADR-005-stage1-research-confirms-wedge.md) | Premature confirm | Superseded → 006 → 007 |
| [ADR-006](./ADR-006-mvp-wedge-after-evaluation.md) | Early wedge conclusion | Superseded by ADR-007 |
| [ADR-007](./ADR-007-mvp-wedge-demo-then-wordpress.md) | Demo-first; WP commercial target | Accepted |
| [ADR-008](./ADR-008-research-paper-after-demo.md) | Paper after empirical demo | Accepted |
| [ADR-009](./ADR-009-working-name-agentready.md) | Working name AgentReady | Accepted |
| [ADR-010](./ADR-010-gtm-hybrid-agency-distribution.md) | Hybrid GTM; agency distribution hypothesis | Accepted |
| [ADR-011](./ADR-011-product-led-aas-parallel.md) | Product-led; AAS parallel | Accepted |
| [ADR-012](./ADR-012-agent-autonomy-opt-in-policy-controlled.md) | Autonomy opt-in; policy-controlled | Accepted |
| [ADR-013](./ADR-013-aas-v01-two-step-booking.md) | AAS v0.1 two-step booking actions | Accepted |
| [ADR-014](./ADR-014-modular-monolith-fastapi.md) | Modular monolith + FastAPI | Accepted |
| [ADR-015](./ADR-015-postgres-primary-store.md) | PostgreSQL primary store | Accepted |
| [ADR-016](./ADR-016-rest-first-transport.md) | REST first; adapters later | Accepted |
| [ADR-017](./ADR-017-alembic-migrations.md) | Alembic migrations | Accepted |
| [ADR-018](./ADR-018-gateway-fail-closed-pipeline.md) | Gateway fail-closed pipeline | Accepted |
| [ADR-019](./ADR-019-capability-registry-descriptive.md) | Capability Registry descriptive only | Accepted |
| [ADR-020](./ADR-020-action-engine-post-authorization.md) | Action Engine post-authorization only | Accepted |
| [ADR-021](./ADR-021-opaque-bearer-agent-authn.md) | Opaque bearer agent AuthN | Accepted |
| [ADR-022](./ADR-022-grant-authz-and-policy-engine.md) | Grant AuthZ + Policy engine | Accepted |
| [ADR-023](./ADR-023-platform-approval-service.md) | Platform Approval Service | Accepted |
| [ADR-024](./ADR-024-demo-dual-interface-domain.md) | Demo dual-interface domain | Accepted |
| [ADR-025](./ADR-025-demo-agent-http-tools.md) | Demo agent HTTP tools (no self-approve) | Accepted |
| [ADR-026](./ADR-026-layered-approval-replay.md) | Layered approval replay defense | Accepted |
| [ADR-027](./ADR-027-stage-15-evaluation-harness.md) | Stage 15 evaluation harness | Accepted |
| [ADR-028](./ADR-028-no-kubernetes-stage-20.md) | No Kubernetes in Stage 20 | Accepted |
