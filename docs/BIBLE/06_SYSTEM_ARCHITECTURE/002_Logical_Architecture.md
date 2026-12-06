# Logical Architecture (C4 Level 2)

**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

## Containers / major modules

```text
                    ┌─────────────────────────────────────────┐
                    │     AgentReady Modular Monolith         │
                    │     (control plane — not booking app)   │
                    │─────────────────────────────────────────│
 Agent Client ─────▶│  Transport: Agent Gateway (HTTP/REST)   │
 (untrusted)        │    routing, envelopes, rate limit       │
                    │─────────────────────────────────────────│
                    │  Authentication (AuthN)                 │
                    │  Authorization (AuthZ / grants)         │
                    │  Policy Engine (ALLOW|DENY|REQUIRES_…)  │
                    │  Consent / Approval Service              │
                    │  Action Engine (execution pipeline)     │
                    │  Audit Writer                           │
                    │  Capability Registry (generic catalog)  │
                    │  Business Adapter (demo workflow first) │
                    │─────────────────────────────────────────│
                    │  PostgreSQL (tenant-scoped)             │
                    └─────────────────────────────────────────┘
                                      │
                                      ▼
                         Demo domain data (e.g. bookings)

 Approval UX (minimal) ◀── Approval Service (tokenized links / API)
 Human Website ◀── independent app; NO dependency on gateway for render
```

AuthN, AuthZ, policy, consent/approval, execution, and audit are **separate concerns** (distinct modules). They MAY share a process in the MVP monolith but MUST NOT be collapsed into a single “AI decides” component. An LLM MUST NOT determine authorization or policy outcomes.

## Module responsibilities

| Module | Responsibility | Must not |
|--------|----------------|----------|
| Gateway (REST transport) | HTTP binding, routing, envelope, rate-limit hooks | Define AAS semantics; embed domain policy; treat REST as the whole protocol |
| Authentication | Establish agent/approver identity | Grant capabilities or decide policy |
| Authorization | Evaluate grants/permissions for the action | Trust client-claimed permissions; call an LLM |
| Policy Engine | ALLOW / DENY / REQUIRES_APPROVAL | Trust client policy fields; use an LLM to decide |
| Consent / Approval | Issue/transition platform approvals | Accept client-minted approvals |
| Action Engine | Execution pipeline, idempotency, timeouts, re-checks | Skip AuthZ/policy/approval re-check; bypass adapter rules |
| Audit Writer | Append audit events | Be mutable via agent API |
| Capability Registry | Discovery documents, capability/action catalogs | Encode salon-only or booking-only core types; execute side effects |
| Business Adapter | Map generic actions → concrete backend | Bypass policy; own control-plane authority |
| Human Website | Human UX | Call agent APIs for page render; authorize agents |

## Genericity

Core modules speak **capability** and **action** names from AAS. Salon branding or appointment booking appears only in demo adapters, demo packages, and MVP conformance profiles — not as hard-coded control-plane domain.

## Protocol adapters (future)

```text
REST (MVP)  →  Gateway  →  shared use-cases (AuthN→…→Audit)
MCP / other →  Adapter  →  same use-cases
```

- **AAS** remains above transports (Volume 05).
- Core domain MUST remain transport-agnostic (ADR-003, ADR-016).

## Evolution to services

Module boundaries exist so AuthN, AuthZ, Policy, Approval, Action Engine, Audit, and adapters can become independently deployable services later **without rewriting the core domain model** (entities, capability/action semantics, approval binding). Extraction changes process topology and network, not the meaning of organizations, grants, approvals, or executions (ADR-014).
