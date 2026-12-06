# 002 Controls

**Status:** Active (Stage 14)  
**Classification:** INTERNAL

Inventory of controls that exist in the private SoT today. Not a compliance attestation.

| Control | Where | Notes |
|---------|-------|-------|
| Opaque bearer AuthN | `agentready_auth` | Hash-only; reject self-minted JWT |
| Credential lifecycle | issue / rotate / revoke / expire | HTTP tested Stage 14 |
| Nonce replay protection | `X-AR-Nonce` | In-memory TTL; `REPLAY_DETECTED` |
| Tenant binding | token org vs path org | `TENANT_MISMATCH` |
| Per-action grants (AuthZ) | `InMemoryGrantStore` | Read ≠ write |
| Policy engine | AAS MVP defaults | `book_appointment` → REQUIRES_APPROVAL; high-risk DENY |
| Client authority rejection | Gateway validation | `FORBIDDEN_CLIENT_AUTHORITY` |
| Approval lifecycle | `ApprovalLifecycle` | PENDING→APPROVED→EXECUTED; TTL; digest |
| Approval execute gate | Gateway approval boundary + adapter | ADR-026 layered replay |
| Action Engine post-auth only | `ActionEngine` | No authorize |
| Idempotency (EXECUTE) | In-memory store | Same key replay; digest conflict |
| Rate limiter | Optional | Default off; Stage 14 enforced-mode test |
| Audit / decision log | In-memory | Request denials & approvals |
| Dual-interface isolation | Human site ≠ gateway | Stage 12 |
| No adapter URL fetch | Demo adapter | SSRF N/A MVP |

## Residual / deferred

- Durable Postgres for credentials, nonce, idempotency, approvals  
- Distributed rate limiting  
- Approver UX channel hardening  
- Formal Stage 30 production hardening  
