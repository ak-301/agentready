# 2026-08-09 — Stage 09 Authentication

- **Stage:** 9
- **Date:** 2026-08-09
- **Reason:** Implement agent AuthN (identity only) with opaque tokens, lifecycle, and replay protection

## Changes

- Package `agentready_auth` (store, issuer lifecycle, bearer authenticator, nonce guard)
- Gateway default AuthN = `GatewayBearerAuthenticator`
- Volume 12 seeded; ADR-021
- Negative AuthN tests (expired/revoked/JWT/replay/tenant mismatch)
- AuthZ/Policy remain fail-closed

## Architecture impact

Real identity boundary before AuthZ; AuthN success does not grant EXECUTE

## Security impact

Hash-only credentials; untrusted claim rejection; nonce replay detection; tenant binding from credential record

## Migration required

None (in-memory; Postgres later)
