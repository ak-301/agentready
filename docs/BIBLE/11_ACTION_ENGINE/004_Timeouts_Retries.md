# Timeouts and Retries

**Status:** Stage 8 (minimal)

## Timeout

Default `timeout_seconds=5.0` per adapter invocation (thread pool). Exceeding → `ACTION_TIMEOUT` (HTTP 504).

## Retries

- Access level &lt; 3 (read/discover): one retry on timeout
- Access level ≥ 3 (prepare/execute): **no** retry (avoid duplicate side effects)

Not a production resilience SLA — no invented capacity numbers.
