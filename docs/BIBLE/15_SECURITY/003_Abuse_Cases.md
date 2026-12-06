# 003 Abuse Cases

**Status:** Active (Stage 14)  
**Classification:** INTERNAL

Concrete abuse attempts exercised or documented in Stage 14. Linked to threat IDs in `001_Threat_Model.md`.

| Abuse case | Expected outcome | Test / note |
|------------|------------------|---------------|
| Call actions with no token | 401 UNAUTHENTICATED | Stage 14 unauthorized |
| Present revoked/stolen token | 401 | Stage 14 revoke |
| Present pre-rotation token | 401; new token works | Stage 14 rotate |
| Present expired token | 401 | Stage 14 expire |
| Reuse `X-AR-Nonce` | 401 REPLAY_DETECTED | Stage 14 nonce |
| Read-only grants try prepare/book | 403 PERMISSION_DENIED | Stage 14 privilege |
| Smuggle `policy`/`grants`/`approved` | 400 FORBIDDEN_CLIENT_AUTHORITY | Stage 14 malicious |
| Self-approve via body flags | 400/403 | Stage 14 tool abuse |
| Book after EXECUTED with new Idempotency-Key | 409 APPROVAL_REPLAY | Stage 14 approval replay |
| Same Idempotency-Key after success | 200 idempotent_replay | Stage 14 |
| Same key, different params | conflict / deny | Stage 14 duplicate tx |
| Token org A on path org B | 403 TENANT_MISMATCH | Stage 14 cross-tenant |
| Foreign approval_id on other tenant gateway | deny | Stage 14 cross-tenant |
| Flood when rate limit enforced | 429 RATE_LIMITED | Stage 14 rate abuse |
| Induce SSRF via adapter | N/A — no URL fetch | Stage 14 surface assert |
| High-risk `payment_charge` | deny | Dual-interface / policy |

## Tool-abuse notes

1. Demo agent tools are **HTTP wrappers only** — they do not grant authority.  
2. Agents must not implement “approve” as a tool they own.  
3. Page content must never be treated as grant or approval evidence.  
4. Oversized / adversarial params must not bypass AuthZ/Policy/Approval.

See also Volume 28 `002_Tool_Use.md` / `003_Failure_Modes.md`.
