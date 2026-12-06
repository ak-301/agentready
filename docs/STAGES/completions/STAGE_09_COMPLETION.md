# Stage Completion Record

## Stage

Stage 09 — Authentication

## Date

2026-08-09

## Objective

Implement agent authentication carefully: establish and verify identity only, without authorization or policy decisions.

## Implemented

- `agentready_auth` package: agent/credential store, opaque token issue/rotate/revoke/expire, hash-only storage
- `BearerTokenAuthenticator` + `GatewayBearerAuthenticator`
- Nonce replay protection (`X-AR-Nonce`)
- Reject self-minted JWTs and body identity claims
- Tenant binding from credential record; gateway path mismatch → `TENANT_MISMATCH`
- Default gateway AuthN wired; AuthZ/Policy/Approval remain fail-closed
- ADR-021; Volume 12; tests (negative AuthN emphasis)

## Architecture Changes

- AuthN is a real boundary; identity ≠ grants

## API Changes

- Authenticated calls require `Authorization: Bearer <ar_agt_…>` and `X-AR-Nonce`
- Missing/invalid credentials → HTTP 401 `UNAUTHENTICATED`

## Database Changes

None (in-memory; Volume 07 entities remain the target model)

## Security Changes

- Untrusted claim rejection; replay detection; hash-only secrets; AuthN≠AuthZ proven in tests

## Tests

- Unit: issue/hash, expire, revoke, rotate, replay, JWT reject
- Integration: valid token reaches AuthZ fail-closed; AuthN+AllowAuthZ can execute reads
- Security: forged JWT, body claims, tenant mismatch, expired, replay, AuthN≠EXECUTE
- **65 passed** across Stages 6–9 suites

## Performance Notes

In-memory hash lookup; no capacity claims.

## Known Limitations

- In-memory credential store
- Nonce required for all AuthN (may relax for some read paths later with ADR)
- No OIDC/SSO yet
- Approver AuthN not in scope

## Open Questions

See CURRENT_STATE §7

## Decisions Made

- ADR-021

## Future Work

Stage 10 — Authorization & Policy (do not start until approved)

## Files Changed

- `services/auth/**`
- Gateway container default AuthN
- tests under `tests/**/auth`
- Bible V00, V05, V12, V15, V39, V40

## Bible Volumes Updated

V00, V05, V12, V15, V39, V40

## Completeness Checklist

[x] Code implemented
[x] Tests written
[x] Tests passed
[x] Integration tests passed where applicable
[x] Security reviewed for this stage
[x] Performance considered
[x] API documentation updated
[x] Architecture documentation updated
[x] Data documentation updated (in-memory note)
[x] Bible updated
[x] Decision log updated
[x] Change log updated
[x] Known limitations recorded
[x] TODOs recorded
[x] Open questions recorded
[x] CURRENT_STATE.md updated
[x] Repository clean/understood
[x] Stage completion report generated

## Status

COMPLETE

## Stop Line

Stage 9 COMPLETE. Awaiting review before Stage 10.
