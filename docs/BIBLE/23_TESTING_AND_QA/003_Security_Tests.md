# Security Tests

**Status:** Active through Stage 14; Stage 15 must not regress

## Existing suites

| Area | Location |
|------|----------|
| Gateway / client authority | `tests/security/gateway/` |
| AuthN | `tests/security/auth/` |
| Policy / AuthZ | `tests/security/policy/` |
| Approval | `tests/security/approval/` |
| Action Engine | `tests/security/ae/` |
| Dual interface | `tests/security/demo_site/` |
| Demo agent | `tests/security/demo_agent/` |
| Stage 14 systematic attacks | `tests/security/stage14/` |

## Stage 15 requirements (when implementing)

- Harness must not bypass AuthN→…→Approval  
- Experiment JSON must not contain bearer tokens (redaction tests)  
- Lab approve hook remains fixture-only  
- Full Stage 14 suite must continue passing  

Threat model: Volume 15. ADR-027.
