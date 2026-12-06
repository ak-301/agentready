# Tokens (Stage 9)

## Decision (ADR-021)

Platform-issued **opaque** bearer tokens (`ar_agt_…`).

- No embedded agent_id / org / role / permission claims in the token string
- Store **SHA-256 hash only**
- Present as `Authorization: Bearer <token>`
- Require `X-AR-Nonce` for replay protection (UUID; single use per agent within TTL)

## Lifecycle

| Operation | Behavior |
|-----------|----------|
| Issue | Generate opaque token; store hash; return plaintext once |
| Authenticate | Hash presented token; lookup; check agent/credential status + expiry |
| Rotate | Revoke old credential; issue new |
| Revoke | Set `revoked_at`; remove hash index |
| Expire | `expires_at` in the past → `UNAUTHENTICATED` |

## Rejected

- Self-minted JWTs (`eyJ…`) as AgentReady credentials
- Client body fields for identity/tenant/role
- Interpreting AuthN success as AuthZ

## Not durable yet

In-memory store for Stage 9; Postgres persistence later (align Volume 07).
