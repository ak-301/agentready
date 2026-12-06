# Architecture Decisions (Index)

Stage 4 stack and shape decisions:

| ADR | Decision |
|-----|----------|
| [ADR-014](../39_DECISION_LOG/ADR-014-modular-monolith-fastapi.md) | Modular monolith with FastAPI for MVP; extract later without rewriting core domain |
| [ADR-015](../39_DECISION_LOG/ADR-015-postgres-primary-store.md) | PostgreSQL as primary store |
| [ADR-016](../39_DECISION_LOG/ADR-016-rest-first-transport.md) | REST as first agent transport; AAS above transports; MCP later via adapter |
| [ADR-018](../39_DECISION_LOG/ADR-018-gateway-fail-closed-pipeline.md) | Gateway pipeline with fail-closed boundary defaults |
| [ADR-019](../39_DECISION_LOG/ADR-019-capability-registry-descriptive.md) | Capability Registry descriptive catalog (no AuthZ) |
| [ADR-020](../39_DECISION_LOG/ADR-020-action-engine-post-authorization.md) | Action Engine post-authorization only |
| [ADR-021](../39_DECISION_LOG/ADR-021-opaque-bearer-agent-authn.md) | Opaque bearer agent AuthN |
| [ADR-022](../39_DECISION_LOG/ADR-022-grant-authz-and-policy-engine.md) | Grant AuthZ + Policy engine |
| [ADR-023](../39_DECISION_LOG/ADR-023-platform-approval-service.md) | Platform Approval Service |
| [ADR-024](../39_DECISION_LOG/ADR-024-demo-dual-interface-domain.md) | Demo dual-interface domain |

See also: ADR-001 (additive layer), ADR-003 (protocol-agnostic), ADR-007 (demo workflow first), ADR-012 (untrusted agents; policy ≠ LLM), ADR-013 (two-step booking demo actions).

- Non-negotiable principles: [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)
- Trust boundaries: [008_Trust_Boundaries.md](./008_Trust_Boundaries.md)
