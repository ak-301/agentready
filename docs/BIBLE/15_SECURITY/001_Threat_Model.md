# Threat Model — Controlled Agent Access

**Status:** Active (Stage 14 formalization)  
**Classification:** INTERNAL  
**Related:** [005_Trust_Model.md](./005_Trust_Model.md), [002_Controls.md](./002_Controls.md), [003_Abuse_Cases.md](./003_Abuse_Cases.md), ADR-012, ADR-026

Default: **agents are untrusted requesters**. AgentReady is the authority.

For each threat: Threat, Attack, Impact, Mitigation, Detection, Test, Residual risk.

---

## Coverage matrix (Stage 14 checklist)

| Checklist | Primary threats | Primary tests |
|-----------|-----------------|---------------|
| Unauthorized agent | T1, T12 | `tests/security/stage14/…unauthorized…`, `tests/security/auth/`, `tests/security/gateway/` |
| Expired / stolen token | T12 | Stage 14 revoked/rotated/expired HTTP tests |
| Privilege escalation | T5 | Stage 14 read-only grant cannot prepare/book |
| Replay | T7 (+ nonce) | Stage 14 nonce + approval replay; `tests/security/auth/` |
| Malicious input | T3, T4 | Stage 14 authority smuggling; gateway validation |
| Tool-abuse notes | T2, T4, T5 | Stage 14 self-approve body; V28 + § Abuse Cases |
| SSRF / injection | (SSRF N/A MVP) | Stage 14 adapter source surface assert |
| Rate abuse | — | Stage 14 enforced rate limit → 429 |
| Duplicate tx | T11 | Stage 14 idempotency conflict + existing AE tests |
| Cross-tenant | T6 | Stage 14 path + approval steal across gateways |
| Formal threat model | this doc | — |

---

### T1 — Unauthorized action request

- **Threat:** Malicious agent requests an action it must not perform  
- **Attack:** Call `book_appointment` / future payment endpoints without grants  
- **Impact:** Unauthorized side effects; business harm  
- **Mitigation:** AuthN + AuthZ grants + policy DENY fail-closed; capability registry  
- **Detection:** AuthZ deny / audit events  
- **Test:** `test_unauthorized_agent_no_token`; policy/auth security suites  
- **Residual risk:** Misconfigured allow policies / grants  

### T2 — False claim of user consent

- **Threat:** Agent asserts user approved when they did not  
- **Attack:** Send `approved=true` / `user_approved` without platform approval  
- **Impact:** Unwanted bookings  
- **Mitigation:** Platform-issued approval lifecycle only; ignore client booleans  
- **Detection:** `FORBIDDEN_CLIENT_AUTHORITY` / `APPROVAL_*` denials  
- **Test:** `test_tool_abuse_agent_cannot_self_approve_via_body`; approval security  
- **Residual risk:** Compromised Approver UX channel (not shipped)  

### T3 — False claim of business authorization

- **Threat:** Agent claims business allowed the action  
- **Attack:** Spoof `policy` / `grants` / `permissions` fields  
- **Impact:** Policy bypass if trusted  
- **Mitigation:** Server-side policy only; reject client authority fields  
- **Detection:** `FORBIDDEN_CLIENT_AUTHORITY`  
- **Test:** Stage 14 malicious input; gateway validation catalog  
- **Residual risk:** Insider admin compromise  

### T4 — Prompt injection → unauthorized requests

- **Threat:** Page/content instructs agent to perform harmful tools  
- **Attack:** Injected FAQ/HTML into agent context  
- **Impact:** Agent attempts denied or approval-gated actions  
- **Mitigation:** Tool allowlists via grants; policy engine; never derive grants from page text  
- **Detection:** Spike in DENY / REQUIRES_APPROVAL  
- **Test:** Authority smuggling; demo-agent no self-approve (content fixtures deferred Stage 28 depth)  
- **Residual risk:** Social engineering of the human approver  

### T5 — Privilege escalation

- **Threat:** Low-privilege agent reaches write/execute actions  
- **Attack:** Read grants only; attempt prepare/book  
- **Impact:** Cross-capability abuse  
- **Mitigation:** Per-action grants; no implied write from read  
- **Detection:** `PERMISSION_DENIED`  
- **Test:** `test_privilege_escalation_read_cannot_prepare_or_book`  
- **Residual risk:** Buggy grant composition  

### T6 — Cross-tenant access

- **Threat:** Agent for Business A acts on Business B  
- **Attack:** Swap `business_id` path; reuse foreign `approval_id`  
- **Impact:** Data leak / wrongful bookings  
- **Mitigation:** Token tenant binding; org-scoped approval store  
- **Detection:** `TENANT_MISMATCH` / `APPROVAL_INVALID`  
- **Test:** Stage 14 cross-tenant; auth tenant mismatch  
- **Residual risk:** Adapter bugs bypassing tenant checks; Stage 22 deeper multi-tenancy  

### T7 — Approval replay

- **Threat:** Reuse an old approval for a fresh execute  
- **Attack:** After `EXECUTED`, book again with a **new** Idempotency-Key  
- **Impact:** Duplicate or stale commits  
- **Mitigation:** Layered: Action Engine same-key idempotent replay; adapter `APPROVAL_REPLAY` for new keys (ADR-026)  
- **Detection:** `APPROVAL_REPLAY` / decision log `APPROVAL_ALREADY_EXECUTED`  
- **Test:** `test_approval_replay_new_idempotency_key_denied`  
- **Residual risk:** Clock skew near expiry — use server time  

### T8 — Approval manipulation

- **Threat:** Modify approval contents  
- **Attack:** Forge `approval_id` / tamper params  
- **Impact:** Unauthorized execute  
- **Mitigation:** Server-stored approval; digest binding; no client approval body trust  
- **Detection:** Digest / binding mismatches  
- **Test:** Approval security suite (param substitution)  
- **Residual risk:** Store compromise  

### T9 — Stale approval

- **Threat:** Approve then conditions change  
- **Attack:** Wait until slot taken; execute later  
- **Impact:** Failed UX or wrong booking if not rechecked  
- **Mitigation:** `expires_at`; domain re-check at commit (`SLOT_UNAVAILABLE`)  
- **Detection:** Execute failures  
- **Test:** Dual-interface slot contention; approval expiry unit tests  
- **Residual risk:** TOCTOU — keep short TTL  

### T10 — Parameter substitution after approval

- **Threat:** User approves slot A; agent executes slot B  
- **Attack:** Change parameters post-approval  
- **Impact:** User fraud / unwanted commitment  
- **Mitigation:** `parameter_digest` binding  
- **Detection:** `APPROVAL_DIGEST_MISMATCH`  
- **Test:** Approval security suite  
- **Residual risk:** Canonicalization bugs in digest  

### T11 — Duplicate execution

- **Threat:** Double book on retries  
- **Attack:** Timeout + retry without stable idempotency; or same key with different body  
- **Impact:** Duplicate appointments  
- **Mitigation:** Idempotency keys on EXECUTE; conflict on digest mismatch  
- **Detection:** `IDEMPOTENCY_KEY_CONFLICT` / idempotent replay meta  
- **Test:** Stage 14 conflict; AE unit/integration  
- **Residual risk:** In-memory store not durable; adapter non-idempotent backends  

### T12 — Unauthorized agent impersonation

- **Threat:** Attacker spoofs another agent identity  
- **Attack:** Stolen / expired / revoked / rotated tokens; forged JWT  
- **Impact:** Attribution fraud; abuse of grants  
- **Mitigation:** Opaque bearer AuthN; hash-only storage; rotate/revoke/expire; nonce replay protection  
- **Detection:** `UNAUTHENTICATED` / `REPLAY_DETECTED`  
- **Test:** Stage 14 stolen/rotated/expired; auth security  
- **Residual risk:** Operator endpoint compromise; durable secret management later  

---

## SSRF note (MVP)

Current demo adapters do **not** fetch caller-supplied URLs. SSRF is **out of attack surface for MVP adapters** by absence of outbound HTTP. Revisit when adapters fetch remote resources.

## Rate limiting note

`rate_limit_enforced` defaults **false**. When enabled, per-business fixed window limits apply (in-memory). Not a distributed production limiter.

## High-risk workflows

Payments, account deletion, medical/legal irreversible ops remain **out of MVP** and default DENY.
