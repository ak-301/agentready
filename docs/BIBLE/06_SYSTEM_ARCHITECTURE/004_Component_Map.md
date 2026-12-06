# Component Map

**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

## In-process modules (MVP modular monolith)

| Component | Concern | Package/area (planned) | Stage build |
|-----------|---------|------------------------|------------:|
| Agent Gateway | REST transport binding | `services/gateway` (**Stage 6 code**) | 6 |
| Capability Registry | Generic capability/action catalog (descriptive; **Stage 7 code**) | `services/capability-registry` | 7 |
| Action Engine | Execution (post-authorization only; **Stage 8 code**) | `services/action-engine` | 8 |
| AuthN | Authentication (identity only; **Stage 9 code**) | `services/auth` | 9 |
| AuthZ | Authorization (grants; **Stage 10 code**) | `services/policy-engine` (`GrantAuthorizer`) | 10 |
| Policy Engine | Policy decisions (**Stage 10 code**) | `services/policy-engine` | 10 |
| Approval Service | Consent / approval (**Stage 11 code**) | `services/approval-service` | 11 |
| Audit Writer | Audit | module or `services/audit-service` | 6+ |
| Demo Business Adapter | First demo workflow only (**Stage 12**) | `integrations/demo-business` + `DemoBusinessAdapter` | 12 |
| Demo Human Site | Independent human UX (**Stage 12**) | `apps/demo-business` | 12 |
| Demo Agent | Untrusted client example | `apps/demo-agent` | 13 |
| Shared schemas | AAS-aligned types | `packages/schemas` | 5–6 |

**Naming note:** Prefer `demo-business` (or similar) over salon-specific package names. Salon/appointment content may appear in demo copy and seed data; **core control-plane packages MUST remain capability/action generic**.

**ADR-014:** Keep these as modules in one deployable until boundaries hurt. Later service extraction MUST preserve the core domain model (no rewrite of organizations, grants, policy outcomes, approvals, executions, audit semantics).

## External actors

| Actor | Trust | Interface |
|-------|-------|-----------|
| Agent client | Untrusted | REST binding of AAS (first transport) |
| Human approver | Trusted after auth to approval UX | Approval API / link |
| Human website visitor | N/A | HTML site only (independent of control plane) |
| Postgres | Trusted datastore | Private network; tenant isolation enforced |

## Denied components in MVP

- Payment service
- Permission Center full UI
- MCP adapter (Stage 24) — will map to same use-cases, not redefine AAS
- WordPress plugin (commercial path after demo proof; not Stage 12)
- Treating the control plane as a booking SaaS product surface
