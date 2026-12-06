# Stage Completion Record

## Stage

Stage 11 — Human Approval

## Date

2026-08-09

## Objective

Build approval workflow for transactional actions: request/state/expiration/rejection/cancellation, wire `book_appointment` to REQUIRES_APPROVAL, audit, tests.

## Implemented

- `agentready_approval`: InMemoryApprovalStore, ApprovalLifecycle, parameter digest, GatewayApprovalService, audit hook
- States: PENDING → APPROVED|REJECTED|EXPIRED|CANCELLED; APPROVED → EXECUTED|FAILED|EXPIRED
- Default TTL 1h; DecisionLog `kind=approval`; `approval.*` audit events
- Gateway defaults wire real Approval Service; prepare creates platform approvals
- ADR-023; Volume 14; tests (unit/integration/security)

## Architecture Changes

- Approval is a real control-plane boundary (no longer fail-closed by default)
- Demo adapter uses ApprovalLifecycle when injected (default container)

## API Changes

- Missing approval → `APPROVAL_INVALID` / `APPROVAL_REQUIRED`
- Expired → `APPROVAL_EXPIRED`; digest mismatch → `APPROVAL_DIGEST_MISMATCH`
- Human decide via lifecycle API (no public approver UX yet)

## Database Changes

None (in-memory; Volume 07 `approvals` remains target)

## Security Changes

- Platform-issued only; client approval claims rejected
- Binding re-validated at EXECUTE; pending cannot execute
- Approval decisions logged and audited

## Tests

- Unit: lifecycle, expiry, reject/cancel, digest/agent mismatch
- Integration: prepare→approve→book; reject→deny; audit events
- Security: client-minted approval; param substitution; pending without approve
- **91 passed** across Stages 6–11 suites

## Performance Notes

In-memory store; no capacity claims.

## Known Limitations

- In-memory approvals
- Approver AuthN / UX channel not built
- No public HTTP decide endpoints yet (lifecycle API + tests)
- TTL not per-tenant configurable

## Open Questions

1. Approval UX channel (email link, dashboard, SMS)?
2. Approver AuthN model?
3. Persist approvals to Postgres when?

## Decisions Made

- ADR-023

## Future Work

Stage 12 — Demo business proof (do not start until approved)

## Files Changed

- `services/approval-service/**`
- Gateway container; demo adapter; engine invoke agent_id/request_id
- tests under `tests/**/approval`
- Bible V00, V14, V39, V40, related maps

## Bible Volumes Updated

V00, V06, V14, V23, V39, V40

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

Stage 11 COMPLETE. Awaiting review before Stage 12.
