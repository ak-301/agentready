# Testing Strategy (incremental)

**Status:** Active through Stage 15

**Stage 6 coverage**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/gateway/` | Catalog, validation, pipeline fail-closed order, tenant mismatch, rate limit |
| Integration | `tests/integration/gateway/` | HTTP routing, envelopes, healthz, invalid JSON |
| Security | `tests/security/gateway/` | Client authority rejection, policy deny codes, default no-success |

**Stage 7 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/registry/` | Provisioning, schemas/risk/permissions, disable, tenant isolation |
| Integration | `tests/integration/registry/` | Cross-tenant discovery denial |
| Security | `tests/security/gateway/` | Discovery hints ≠ grants; disabled capability |

**Stage 8 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/ae/` | Auth-context fail-closed, read/prepare/book, idempotency |
| Integration | `tests/integration/ae/` | HTTP authorized demo workflow |
| Security | `tests/security/ae/` | No permission smuggling; approval required; default AuthN |

**Stage 9 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/auth/` | Issue/hash, expire, revoke, rotate, replay, JWT reject |
| Integration | `tests/integration/auth/` | Valid token → AuthZ boundary; AuthN≠AuthZ |
| Security | `tests/security/auth/` | Forged JWT, body claims, tenant mismatch, replay |

**Stage 10 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/policy/` | Grants, AuthZ, policy defaults/overrides, decision log |
| Integration | `tests/integration/policy/` | Grant allow → execute; no grant; REQUIRES_APPROVAL path |
| Security | `tests/security/policy/` | Client policy/permission smuggling; override DENY |

**Stage 11 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/approval/` | Lifecycle, expiry, reject/cancel, digest binding |
| Integration | `tests/integration/approval/` | prepare→approve→book; reject deny; audit |
| Security | `tests/security/approval/` | Forged approval; param substitution; pending deny |

**Stage 12 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Integration | `tests/integration/demo_site/` | Human site; dual interface; failure isolation |
| Security | `tests/security/demo_site/` | Approval still required; slot contention |

**Stage 13 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Integration | `tests/integration/demo_agent/` | Demo agent full flow |
| Security | `tests/security/demo_agent/` | No self-approve |

**Stage 14 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Security | `tests/security/stage14/` | Systematic attack suite |

**Stage 15 additions**

| Layer | Location | Focus |
|-------|----------|-------|
| Unit | `tests/unit/demo_eval/` | Schema; N/A metrics; redaction |
| Integration | `tests/integration/demo_eval/` | Comparison both arms |
| Security | `tests/security/demo_eval/` | No token leakage in results |

## Principles

- Prefer real fail-closed defaults over fake allow-all “success”
- Test doubles are explicit and test-only
- Do not invent performance benchmarks
