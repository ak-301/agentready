# Idempotency (Action Engine)

**Status:** Stage 8

## Rules

1. Level 4 EXECUTE requires `Idempotency-Key` header (mapped into execution request).
2. Same key + equivalent params → replay prior result (`idempotent_replay` meta).
3. Same key + different params → `IDEMPOTENCY_KEY_CONFLICT` (HTTP 409).
4. Scope: `(organization_id, action_name, key)`.
5. Store is in-memory for Stage 8 (not durable).

READ/DISCOVER and prepare do not require idempotency keys in Stage 8.
