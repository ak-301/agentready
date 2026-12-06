# Selected Safe Code — Allowlist

**Status:** Active  
**Default:** **EMPTY** (no implementation code published)  
**Classification:** INTERNAL process; allowlisted files become PUBLIC when published

## Policy

“Selected safe code” in the public repo means **only** files listed below after:

1. Human authorization  
2. `PUBLIC_RELEASE_CHECKLIST` pass  
3. Confirmation the snippet does not expand attack surface or leak PRIVATE IP  

Do **not** copy `services/**`, auth/crypto, policy engines, approval lifecycle, or adapters by default.

## Allowlist

| Path (relative to public repo) | Source (private) | Approved by | Date | Notes |
|--------------------------------|------------------|-------------|------|-------|
| _(none)_ | — | — | — | Default empty |

## Candidates for future review (not approved)

| Candidate | Risk | Notes |
|-----------|------|-------|
| Public-safe architecture diagram as SVG/Mermaid only | Low | Prefer docs, not runtime |
| Sanitized envelope/request shape example (fictional) | Low–med | Must be illustrative, not production secrets |
| Demo HTML CSS-only screenshot companion | Low | No live tokens |

## Rejected by default

- `agentready_auth/**`  
- `agentready_policy/**`  
- `agentready_approval/**`  
- Gateway pipeline internals  
- Full test suites  
- Any file containing real credentials or signing material  
