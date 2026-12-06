# AgentReady

**AI-Agent Accessibility & Control Layer for Existing Websites**

**Personal Engineering & Research Project**

---

AgentReady explores how existing human-facing websites can expose **secure, structured capabilities** to AI agents — without replacing the human web experience.

> Agents are untrusted requesters. AgentReady is the authority.  
> The LLM does not determine its own permissions.

---

## Overview

Human websites are designed primarily for humans. AI agents increasingly need structured ways to discover information and perform **authorized** business actions.

AgentReady is a **control / accessibility layer**: businesses expose selected capabilities to agents while preserving the existing human website.

| AgentReady is | AgentReady is not |
|---------------|-------------------|
| An agent accessibility & control layer | A salon booking application |
| A structured interface for selected capabilities | A Calendly clone |
| Business-controlled AuthN → AuthZ → Policy → Approval → Execute → Audit | A chatbot or autonomous booking agent |
| Compatible with keeping human UX intact | An industry standard or commercial SaaS (today) |

Appointment booking is the **first controlled demonstration workflow** used to prove the architecture — not the product definition.

---

## Core idea

```text
Existing Human Website
        +
AgentReady Control Layer
        ↓
AI-Agent Accessible Business Capabilities
```

- The **human website remains intact** and independent.
- AI agents interact through a **structured control interface**.
- If the control plane is down, the human site can continue to work.

---

## Problem

Common approaches create friction or risk:

| Approach | Limitation |
|----------|------------|
| GUI / browser automation | Fragile, hard to govern, poor for permissions |
| Unstructured websites | Agents scrape HTML; no clear capability contract |
| One-off integrations | Do not generalize across businesses |
| Uncontrolled agent actions | Businesses cannot safely grant write access |

AgentReady explores a **permissioned, auditable** alternative: declare capabilities, authorize requests, require approval when needed, then execute via adapters.

This README does not claim market size, adoption, or competitor rankings.

---

## Solution

A modular control plane that separates concerns:

1. **Discovery** — what the business exposes  
2. **Capabilities / actions** — structured operations  
3. **Authentication (AuthN)** — who is the agent?  
4. **Authorization (AuthZ)** — what grants exist?  
5. **Policy** — ALLOW / DENY / REQUIRES_APPROVAL  
6. **Human approval** — scoped consent when required  
7. **Execution** — Action Engine → Business Adapter  
8. **Audit** — record what happened  

---

## Trust model

- **Agents are untrusted requesters.**
- **AgentReady is the authority** for identity verification, grants, policy, approval binding, and execution gating.
- **The LLM does not determine its own permissions.**
- Client-supplied “I am approved” / permission claims are rejected.
- High-risk actions (e.g. payments) are **denied / outside MVP**.

---

## Architecture

```text
AI Agent
   ↓
Agent Gateway (REST / AAS binding)
   ↓
AuthN → AuthZ → Policy → Approval (when required)
   ↓
Action Engine
   ↓
Business Adapter
   ↓
Existing Website / Business System
   ↓
Audit
```

The **human website** is a separate surface. It is not the Agent Gateway and must not depend on control-plane health for basic human use.

---

## AAS v0.1

**AAS** = Agent Accessibility Specification.

- Current version: **AAS v0.1**
- AAS v0.1 is a **project specification** for AgentReady.
- It is **not** an industry standard or an externally adopted standard.

---

## MVP (controlled proof)

Demonstration path (appointment booking as the first workflow):

```text
READ / DISCOVER
  → services + availability
  → prepare booking
  → policy (REQUIRES_APPROVAL)
  → human approval (scoped, time-bounded)
  → book
  → audit
```

```text
payments / high-risk / sensitive actions
  → DENY / outside MVP
```

---

## Demo — dual interface

| Interface | Experience |
|-----------|------------|
| **Human** | Normal website; normal human booking UX |
| **Agent** | Structured AgentReady discovery → prepare → approval → execute → audit |

The human website does **not** depend on the AgentReady control plane. Control-plane failure should not unnecessarily destroy the human experience.

See [docs/demo/DUAL_INTERFACE.md](./docs/demo/DUAL_INTERFACE.md).

---

## Engineering

Implemented and present in the private development work (summarized here):

| Area | Choice |
|------|--------|
| Language | Python 3.11+ |
| API | FastAPI, REST |
| Validation | Pydantic / JSON Schema |
| Architecture | Modular monolith (extractable module boundaries) |
| Persistence (design) | PostgreSQL + Alembic planned (ADRs); current demo uses in-memory stores |
| Tests | pytest — **99 passed** (verified local suite covering unit / integration / security paths) |

Deeper notes: [docs/engineering/TECH_STACK.md](./docs/engineering/TECH_STACK.md).

---

## Security (high level)

- Untrusted agents; fail-closed defaults  
- AuthN ≠ AuthZ ≠ Policy ≠ Approval  
- Scoped, expiring approvals; re-validated at execute  
- Tenant isolation  
- Idempotency for execute  
- Auditability of decisions and outcomes  

This public documentation intentionally omits exploitable implementation detail.

---

## Testing

- Positive paths (discovery, reads, prepare, approve, book)  
- Negative / security paths (forged claims, missing grants, pending without approve, parameter binding mismatch, isolation)  
- Dual-interface and failure-isolation checks for the demo  

**Verified count:** 99 passed (local suite as of this documentation’s review date).  
Do not treat this as a production certification.

---

## Current status

**Implemented (private development):** control-plane pipeline through approval; capability registry; action engine; demo dual-interface website integration proof.

**Not claimed:** production-ready SaaS, public deployment, WordPress plugin, industry adoption, funding, incorporation.

---

## Roadmap (high level)

- End-to-end demo agent client  
- Hardening and evaluation  
- Human UX regression discipline  
- Future: Evaluate WordPress and other CMS integrations as potential deployment paths  

Detailed internal roadmap remains private.

---

## Project classification

**Personal Engineering & Research Project** with startup potential.

Not an incorporated startup, funded company, or commercial product unless/until those facts become true.

---

## Documentation

| Area | Link |
|------|------|
| Overview | [docs/overview/](./docs/overview/) |
| Architecture | [docs/architecture/](./docs/architecture/) |
| AAS | [docs/aas/](./docs/aas/) |
| Security | [docs/security/](./docs/security/) |
| Demo | [docs/demo/](./docs/demo/) |
| Engineering | [docs/engineering/](./docs/engineering/) |
| Decisions | [docs/decisions/](./docs/decisions/) |
| Resume summary | [docs/overview/RESUME_PROJECT_SUMMARY.md](./docs/overview/RESUME_PROJECT_SUMMARY.md) |

---

## Author

**Aniket** (`ak-301`) — personal engineering / research project.

---

## License

All rights reserved unless a license is explicitly chosen.  
See repository `LICENSE`. This is not an invitation to reuse proprietary implementation.

---

## Honesty note

**There is one AgentReady.** Public vs private are **access levels**, not two products.

```text
Same project: AgentReady
├── Public surface / public GitHub representation  → overview, architecture, AAS, security principles, demo, resume docs
└── Private source of truth (+ future private app) → full code, Bible, security impl, strategy, IP
```

Complete implementation stays protected until intentionally released.  
Public GitHub materials are the **public representation** of the same AgentReady project — not a separately branded product.


