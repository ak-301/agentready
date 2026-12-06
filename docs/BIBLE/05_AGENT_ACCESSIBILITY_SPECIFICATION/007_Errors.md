# Errors (AAS v0.1)

## Requirements

1. Failed requests MUST return a structured error object with at least:
   - `code` (stable machine string)
   - `message` (safe for end users / agents; no secrets)
   - `retryable` (boolean)
2. Errors SHOULD include `suggested_actions` and/or `alternatives` when recoverable (e.g., slot unavailable).
3. Errors MUST NOT include stack traces, internal hosts, or other tenants’ data.
4. AuthN failures and AuthZ/policy `DENY` MUST be distinguishable via `code` classes (e.g., `UNAUTHENTICATED` vs `PERMISSION_DENIED` vs `POLICY_DENIED`).
5. Approval failures MUST use distinct codes where applicable:
   - `APPROVAL_REQUIRED`
   - `APPROVAL_EXPIRED`
   - `APPROVAL_REJECTED`
   - `APPROVAL_DIGEST_MISMATCH`
   - `APPROVAL_INVALID`
6. `SLOT_UNAVAILABLE` (or equivalent) MUST be used when execute-time availability check fails.

## Informative example

```json
{
  "code": "APPROVAL_REQUIRED",
  "message": "Booking requires human approval before execution",
  "retryable": false,
  "details": {
    "approval_id": "apr_123",
    "expires_at": "2026-08-08T20:00:00-04:00"
  }
}
```

Note: MVP MAY return approval material in `result` + `policy.decision=REQUIRES_APPROVAL` instead of an error; either pattern is allowed if consistent and documented. Silent success with a booking MUST NOT occur.
