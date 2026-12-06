# Data Architecture Overview — MVP

**Status:** Stage 5  
**Store:** PostgreSQL (ADR-015)  
**Bound by:** AAS v0.1, ADR-012, ADR-013, Stage 4 architecture, [Non-negotiable principles](../06_SYSTEM_ARCHITECTURE/009_Non_Negotiable_Principles.md)

## Product vs demo data

AgentReady’s schema is a **control-plane** schema (tenants, agents, grants, policy, approvals, executions, audit, idempotency). It is **not** a booking-application schema.

Appointment booking tables (`demo_services`, `demo_bookings`) exist only to support the **first demonstration workflow**. They MUST stay clearly named/separated from core control-plane entities so future capabilities do not require a domain rewrite.

## Goals

1. Support MVP conformance (discover → prepare → approve → execute → audit) for the demo booking workflow
2. Enforce **tenant isolation** (`organization_id`) in data access patterns
3. Keep schema minimal — no payments, no Permission Center product tables
4. Prefer code-defined **generic** action catalogs + DB enablement/grants over duplicating full AAS catalogs
5. Preserve separation of AuthN/AuthZ/policy/approval/execution/audit concerns at the data level (distinct tables / writers)

## Logical → physical mapping

| Logical entity (stage list) | MVP physical approach |
|-----------------------------|------------------------|
| Organization | `organizations` |
| Website | `websites` |
| Integration | `integrations` |
| Agent | `agents` (+ credential secret hash) |
| User | `users` (approvers/principals) |
| Capability | Code catalog + `organization_capabilities` enable rows |
| Action | Code catalog (AAS names); grants reference `action_name` |
| Permission | `permissions` |
| Policy | Code defaults + optional `policy_rules` overrides |
| Approval | `approvals` |
| Request | Embedded in `approvals` (prepare creates approval); optional `action_requests` if needed for tracing |
| Execution | `executions` |
| AuditEvent | `audit_events` |
| (demo domain) Service / Booking | `demo_services`, `demo_bookings` — **demo only** |
| Idempotency | `idempotency_keys` |

## Non-goals

- Multi-currency ledger, CRM, CMS content tables
- Storing raw agent JWTs or passwords in plaintext
- Soft-delete everywhere “just in case”
- Elevating booking tables to “core product” status
- Salon-specific core tables
