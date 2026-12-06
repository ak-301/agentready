# System Overview

**Status:** Stage 4 architecture (principles clarified post–Stage 5 review gate)  
**Bound by:** AAS v0.1, Volume 03 PRD, ADR-001, ADR-007, ADR-012, ADR-013, [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

## Product identity (non-negotiable)

AgentReady is an **agent-accessibility and control platform**: it exposes selected business capabilities to software agents under authentication, authorization, policy, consent/approval, execution gating, and audit.

AgentReady is **not** a booking application. Appointment booking is the **first demonstration workflow** (MVP conformance profile). The control plane is **capability/action generic**; demo booking backends and `demo_*` tables are adapters and sample domain data, not the core product model.

## One-sentence architecture

Agents call a **transport adapter** (REST first) into a **modular monolith control plane** that enforces AuthN → AuthZ → policy → approval (when required) → execution → audit before a **Business Adapter** performs side effects — while the **human website** remains a separate, independent surface that must keep working if the control plane is down.

## Context (C4 Level 1)

```text
┌──────────────┐     ┌─────────────────────┐     ┌──────────────────┐
│ End User     │     │ Agent Client        │     │ Business Owner   │
│ (approver)   │     │ (untrusted)         │     │ (config later)   │
└──────┬───────┘     └──────────┬──────────┘     └────────┬─────────┘
       │ approve                │ AAS actions              │ (future UI)
       ▼                        ▼                          ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        AgentReady Control Plane                      │
│  AuthN · AuthZ · Policy · Approval · Action Engine · Audit           │
│  (capability/action generic — not a booking product)                 │
└───────────────────────────────┬─────────────────────────────────────┘
                                │ business adapter (demo workflow first)
                                ▼
                     ┌────────────────────┐
                     │ Demo domain        │
                     │ (e.g. booking      │
                     │  store for MVP)    │
                     └────────────────────┘

┌──────────────────────────────────────────┐
│ Human Website (demo)  ← independent UX   │
│ HTML/CSS/JS — NOT replaced by AgentReady │
│ MUST remain usable if control plane down │
└──────────────────────────────────────────┘
```

## Spec vs transport

- **AAS (Volume 05)** = conceptual / normative specification layer (capabilities, actions, policy outcomes, approval binding, audit).
- **REST (Volume 08)** = first **transport binding** of AAS (ADR-016). REST does not define the entire AgentReady protocol; future adapters (e.g. MCP) map to the same use-cases.

## Design goals

1. Preserve human website (additive only; fail-safe)
2. Enforce AAS security semantics (LLM MUST NOT determine authorization or policy)
3. Small-team shipability (modular monolith first; extract services later without rewriting the core domain model)
4. Clear seams for later service split and WordPress (or other) adapters
5. Protocol-agnostic core (REST now; adapters later)
6. Explicit trust boundaries and tenant isolation (`organization_id`)

## Non-goals (this stage)

- Implementing services / runtime product code
- Kubernetes
- Multi-region HA design
- Full Permission Center UI
- Building a general-purpose booking SaaS
