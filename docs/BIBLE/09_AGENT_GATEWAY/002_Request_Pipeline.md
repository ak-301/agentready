# Request Pipeline

**Status:** Stage 6

## Ordered stages

1. **Request identity** — `request_id`, `correlation_id` (from `X-Correlation-ID` or generated)
2. **Validation** — JSON object shape; reject client authority fields
3. **Rate limit** — optional fixed-window per `business_id` (off by default; honest when off)
4. **Authentication** — establish principal; bind tenant; fail closed if unimplemented
5. **Authorization** — grants check; fail closed if unimplemented
6. **Policy** — `ALLOW` | `DENY` | `REQUIRES_APPROVAL`; platform code only (never LLM); fail closed if unimplemented
7. **Capability / action resolution** — static catalog lookup; `ACTION_NOT_FOUND` if unknown
8. **Approval boundary** — consulted for approval-gated actions; fail closed if unimplemented
9. **Execution handoff** — Action Engine boundary; fail closed if unimplemented
10. **Result validation** — reject authority-shaped fields in results
11. **Structured response** — AAS envelope
12. **Audit** — write terminal event (success or deny)

## Fail-closed rule

Unimplemented security/execution boundaries return:

- `error.code = COMPONENT_NOT_IMPLEMENTED`
- `error.details.component` ∈ {`authn`,`authz`,`policy`,`approval`,`execution`}
- HTTP **501**
- `result = null`

No fake “always allow” production defaults.

## Tenant isolation

Path `business_id` is the tenant key. Authenticated `principal.organization_id` MUST equal path `business_id` or the request is denied (`TENANT_MISMATCH`).
