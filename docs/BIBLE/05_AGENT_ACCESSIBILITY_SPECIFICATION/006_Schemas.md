# Schemas and Envelopes (AAS v0.1)

## Requirements

1. Action inputs and outputs MUST be described with a machine-readable schema (JSON Schema or equivalent).
2. Timestamps MUST use ISO-8601 with offset or `Z`.
3. Money, if present, MUST use a documented representation (integer minor units **or** decimal string) consistently within an `interface_version`.
4. Unknown fields on Level 4 EXECUTE inputs MUST be rejected (fail closed). For read APIs, unknown fields in responses MAY be ignored by clients.
5. Every response SHOULD use a common envelope:

```json
{
  "request_id": "req_...",
  "correlation_id": "corr_...",
  "aas_version": "0.1",
  "result": {},
  "error": null,
  "policy": {
    "decision": "ALLOW"
  },
  "meta": {}
}
```

6. When decision is `REQUIRES_APPROVAL`, `result` MUST include approval material sufficient for the client to proceed (at least `approval_id` and `expires_at`), or `error` MUST be absent and policy block present — implementations MUST document one consistent pattern. **MVP MUST return `approval_id` without committing the booking.**
7. `meta` MUST NOT be required for correctness of authz.
