# AgentReady Trust Model

**Status:** Stage 1 product/architecture refinement (ADR-012)  
**Default assumption:** Software agents are **untrusted requesters**.

---

## 1. Parties

| Party | Role |
|-------|------|
| **Human visitor** | Uses the unchanged human website |
| **End user (principal)** | Person on whose behalf an agent acts |
| **Business** | Owns the site, data, and capability exposure |
| **Agent operator** | Organization running the agent software |
| **Agent instance** | Specific agent client making requests |
| **AgentReady platform** | Control layer: authn, authz, policy, approval binding, execution gate, audit |
| **Business backend / adapter** | System of record that performs side effects |

**Stage 9:** Agent AuthN uses platform-issued opaque bearer tokens (ADR-021 / Volume 12). Authentication establishes identity only — never EXECUTE rights.

**Stage 10:** Grant AuthZ + platform Policy (ADR-022 / Volume 13) decide ALLOW / DENY / REQUIRES_APPROVAL. AuthN ≠ AuthZ ≠ Policy ≠ Approval.

**Stage 11:** Platform Approval Service (ADR-023 / Volume 14) owns create/approve/reject/cancel/expire/validate/execute. Consent ≠ AuthN ≠ AuthZ ≠ Policy.

---

## 2. Who is trusted vs untrusted

| Actor | Trust posture |
|-------|----------------|
| Agent (model + tool loop) | **Untrusted** — may hallucinate, lie about permissions, be prompt-injected, retry unsafely |
| Agent operator credentials | Trusted only after successful **authentication**; still least-privilege thereafter |
| End-user approval signal | Trusted only if issued/verified by AgentReady approval system (not agent-reported) |
| Business policy config | Trusted as business intent once authenticated admin change is recorded |
| AgentReady policy/execution services | **Trusted computing base** for authorization decisions (must be hardened) |
| Human website frontend | Not an authorization oracle for agent actions |

**Critical rule:** Never trust an agent statement such as “I have permission” or “the user already approved.”

---

## 3. What each party controls

### Agent controls
- What it *requests*
- How it phrases recommendations to the user (outside our UI)
- Retry behavior (subject to rate limits)

### User controls
- Whether to approve a specific scoped action (consent/approval)
- Whether to use an agent at all
- Their own account credentials where user-delegated auth exists (future)

### Business controls
- Which capabilities/actions/resources are exposed
- Default allow/deny/approval requirements
- Which agents/operators are accepted (when supported)
- Rate limits, risk thresholds, data visibility
- Permanent denials (e.g., payments in MVP)

### AgentReady controls
- Independent evaluation of identity → permission → policy → approval binding → execution eligibility
- Audit trail integrity (design goal)
- Fail-closed behavior on uncertainty
- Ensuring human site remains independent (fallback)

---

## 4. Where enforcement happens

```text
Authentication     → AgentReady Auth service ("Who are you?")
Authorization      → Permission bindings ("What role/grants exist?")
Policy             → Policy engine (ALLOW / DENY / REQUIRES_APPROVAL)
Consent/Approval   → Approval service (scoped, expiring, re-checked)
Execution          → Action engine + business adapter (side effects)
Audit              → Audit service (append-only event record)
```

These must **not** be collapsed into a single “AI said OK” step.

---

## 5. Separation of three authorizations

| Concept | Question |
|---------|----------|
| **Business authorization** | Does this business allow this capability/action under policy? |
| **User consent / approval** | Did this user approve *this* scoped request? |
| **Agent identity** | Which agent is asking? |

All three may be required for EXECUTE on user-delegated transactional actions.

---

## 6. Product model (trusted architecture picture)

```text
Existing Human Website
        +
AgentReady Control Layer
        ↓
Controlled Agent Accessibility
```

Not: AI takes over the website.  
Not: Website becomes a chatbot.

---

## 7. Implications for MVP

- Booking EXECUTE defaults to **REQUIRES_APPROVAL**
- Payments / account changes / sensitive data: **DENY**
- Demo must prove control path, not only speed

See ADR-012.
