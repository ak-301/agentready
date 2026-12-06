# ADR-012 — Agent Autonomy Is Opt-In and Policy-Controlled

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-001, ADR-007, ADR-011
- **Evidence / docs:** Trust Model, Access Levels, Permission Center, Policy Engine, Approval Model (Volumes 13–15)

## Context

AgentReady exposes website capabilities to software agents. Without explicit product constraints, the system could be misunderstood as “give agents control of the website,” which businesses will reject and which creates severe security risk.

## Problem

1. Unrestricted agent write access is a deal-breaker for adoption.
2. LLM/agent runtime cannot be trusted to decide its own permissions.
3. Human approval, business authorization, and agent identity are easy to collapse incorrectly into one concept.
4. MVP must demonstrate control (permissions + approval + audit), not only automation speed.

## Decision

**Agent autonomy is opt-in and policy-controlled.**

1. Agents are **untrusted requesters**.
2. AgentReady is the **authority** for authentication, authorization, policy, consent/approval binding, execution gating, and audit.
3. Default posture: deny writes unless explicitly allowed; transactional actions **require approval** unless the business later opts into autonomy for specific actions.
4. Formal access ladder: **READ → DISCOVER/RECOMMEND → REQUEST/PREPARE → EXECUTE**.
5. Policy engine returns **ALLOW / DENY / REQUIRES_APPROVAL** and is **separate from any LLM**.
6. Never trust an agent’s claim that it “has permission” or “has user consent.”
7. Distinguish **Authentication / Authorization / Consent / Policy / Execution / Audit**.
8. High-risk actions (payments, account deletion, sensitive PII changes, medical/legal irreversible ops) are **out of MVP** and denied/restricted by default in architecture.

## Alternatives considered

| Alternative | Why rejected |
|-------------|--------------|
| Full agent autonomy by default | Adoption and security failure |
| LLM decides permissions via prompt | Not enforceable; prompt injection vulnerable |
| Chatbot UX as the product | Not infrastructure; changes human experience model |
| Browser automation with soft “be careful” instructions | Not a control layer |

## Security reasoning

Least privilege, fail-closed authz, scoped approvals, re-check before execute, idempotency, audit, untrusted agent assumption.

## Product reasoning

Businesses buy **control + readiness**, not “AI takeover.” Positioning candidates: “AI agents can access your business — on your terms.”

## Consequences

- Stage 2 PRD must include discovery, authn/authz, policy, approval, execution, audit as functional requirements.
- AAS must define identity, permission, policy, consent, approval, risk, audit concepts.
- MVP booking demo must show REQUIRES_APPROVAL path, not only silent book.
- Implementation of full engines remains staged (9–14); this ADR binds design now.

## Future implications

- Agent Permission Center UI (Stage 17+)
- Per-agent permission differentiation
- Optional autonomy for selected low-risk actions after business opt-in

## Revisit if

- Empirical evidence shows businesses demand default autonomy for specific low-risk reads/writes *and* security model still holds
- A regulated vertical requires stronger controls than this model (tighten, don’t loosen casually)
- External standards mandate different consent binding — adapt via ADR
