# Rate Limiting

**Status:** Stage 6 (minimal)

## Behavior

- Interface: `RateLimiter.check(ctx)`
- Implementation: in-process fixed window per `business_id`
- Config:
  - `AGENTREADY_RATE_LIMIT_ENFORCED` (default **false**)
  - `AGENTREADY_RATE_LIMIT_PER_MINUTE` (default 120)

When not enforced, the gateway records `meta.rate_limit.enforced=false` and does **not** pretend a production edge limiter exists.

When enforced and exceeded: `RATE_LIMITED` + HTTP 429.

## Limitations

- Not distributed
- Not IP/credential-aware beyond business_id
- Not a substitute for Stage 20 hardening
