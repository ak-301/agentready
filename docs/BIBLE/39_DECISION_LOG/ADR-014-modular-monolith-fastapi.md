# ADR-014 — Modular Monolith with FastAPI for MVP

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** Stage 4 architecture

## Context

We need to implement gateway, registry, policy, approval, action, audit, and adapter. Splitting into many networked microservices early increases ops cost without proven scale need.

## Decision

1. Ship MVP as a **modular monolith** (one deployable app, clear internal module boundaries).
2. Use **Python + FastAPI** for the control plane HTTP API.
3. Allow later extraction of modules into independently deployable services when boundaries/load demand it.
4. Extraction MUST preserve the **core domain model** (organizations/tenants, agents, grants, policy outcomes, approvals, executions, audit semantics, capability/action catalogs). Changing deploy topology MUST NOT require rewriting those meanings.
5. AgentReady remains a **control plane**, not a booking application; demo booking is adapter/conformance scope only.

## Consequences

- Faster iteration for Stages 6–13
- Single Postgres for MVP (control-plane tables + demo domain tables clearly separated)
- Must keep modules separable (no spaghetti imports across domain rules)
- Service split later is a packaging change, not a domain redesign

## Alternatives rejected

| Alternative | Why rejected for MVP |
|-------------|----------------------|
| Many microservices from day one | Ops overhead; premature |
| Node/Nest-only stack | FastAPI fits typed OpenAPI + Python test culture already planned in blueprint; revisit only with strong reason |
| Kubernetes-first deploy | Violates “no K8s for prestige” |
| Booking-centric monolith with salon domain in core | Violates control-platform identity and genericity |

## Revisit if

Module ownership conflicts, independent scaling needs, or team skill-mix strongly favors another stack before significant code exists — without abandoning domain-model continuity.
