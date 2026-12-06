# Rate Limits (AAS v0.1)

## Requirements

1. Implementations SHOULD enforce rate limits per `agent_id` / `operator_id` and per `business_id`.
2. When limited, servers MUST return a structured error with a distinct code (e.g., `RATE_LIMITED`) and SHOULD include retry guidance when known.
3. Rate limits MUST NOT be bypassable by unauthenticated callers if auth is required.
4. Specific numeric quotas are implementation-defined (TBD in operations docs; not part of AAS normative values).
5. Businesses MAY configure stricter limits; platform MUST still enforce baseline abuse protections.
