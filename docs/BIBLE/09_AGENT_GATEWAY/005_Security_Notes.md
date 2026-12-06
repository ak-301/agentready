# Gateway Security Notes (Stage 6)

## Review surface

| Topic | Stage 6 stance |
|-------|----------------|
| Untrusted agents | All agent routes enter pipeline; no silent success on defaults |
| LLM ≠ authz | No LLM calls in gateway; PolicyEngine protocol is code-only |
| Separate concerns | Distinct protocols for AuthN/AuthZ/Policy/Approval/Execution/Audit |
| Fail closed | Unimplemented boundaries → 501 `COMPONENT_NOT_IMPLEMENTED` |
| Client authority | Rejected at validation |
| Tenant isolation | Path business_id vs principal.organization_id |
| Human site fail-safe | `/healthz` is control-plane only; no human site coupling |
| Audit | In-memory only — not tamper-evident, not durable |

## TODOs (later stages)

- Durable audit writer (audit-service)
- Real token AuthN + grant AuthZ
- Policy engine defaults per AAS
- Approval digest binding
- Distributed rate limits
