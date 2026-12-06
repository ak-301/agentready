# Authentication — Security Notes (Stage 9)

| Topic | Stance |
|-------|--------|
| Untrusted agents | Opaque platform tokens only |
| Fail closed | Missing/invalid/expired/revoked → 401 `UNAUTHENTICATED` |
| Replay | Nonce reuse → `REPLAY_DETECTED` |
| Tenant | Credential org binding; gateway rejects path mismatch |
| AuthN ≠ AuthZ | Valid token without grant → `PERMISSION_DENIED` (Stage 10 AuthZ) |
| No plaintext storage | Hash-only credentials |
| Claim smuggling | Body identity/authority fields rejected at validation |

## TODOs

- Persist agents/credentials in Postgres
- Secret manager for issuance in staging/prod
- Optional shorter-lived tokens + refresh pattern
