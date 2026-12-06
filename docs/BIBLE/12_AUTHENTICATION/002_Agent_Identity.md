# Agent Identity

**Status:** Stage 9

## Model (aligned with Volume 07)

- `agents`: id, organization_id, name, status (`active`/`revoked`)
- `agent_credentials`: token_hash only, expires_at, revoked_at, organization_id denormalized

## Rules

1. Platform registers agents per tenant.
2. Revoking an agent revokes all of its credentials.
3. Identity verification returns `VerifiedIdentity` — never a permission set.
4. Path `business_id` must match verified `organization_id` (gateway tenant check).
