# Stage Completion Record

## Stage

Stage 15 — Testing + Evaluation

## Date

2026-08-09

## Objective

Build evaluation framework comparing AgentReady control path vs deterministic scripted browser baseline on the appointment-booking AAS demonstration workflow.

## Implemented

- `apps/demo-eval` (`demo_eval`): schema, redaction, file store, Arm A, Arm B, comparison driver, CLI `demo-eval`
- Arm A: demo agent → full Gateway pipeline; lab-only `ApprovalLifecycle.approve` fixture
- Arm B: scripted HTTP against `apps/demo-business` only (`gateway_used=false`)
- Results: `research/experiments/*.json` (gitignored); secrets redacted
- Optional LLM metrics stored as **N/A** (not 0)
- Tests: unit + integration + security
- Full suite: **123 passed**

## Architecture Changes

- Additive evaluation client only; no control-plane reorder; AAS unchanged

## API Changes

None

## Database Changes

None (file-based research results only)

## Security Changes

- Redaction of tokens/secrets in experiment JSON
- Deny-without-approve measurement retained
- No control bypass for scores

## Tests

- `tests/unit/demo_eval/`
- `tests/integration/demo_eval/`
- `tests/security/demo_eval/`
- Regression: full suite green

## Performance Notes

Wall-clock trial timings only. Initial run = **pilot/harness validation (n=1 paired happy-path)**. Not production SLOs; not statistical conclusions; do not advertise arm performance advantage from this pair.

## Known Limitations

- Scripted baseline ≠ LLM GUI agent (deferred)
- Lab approve ≠ Approver UX
- In-memory SoR; timing variance across machines
- **n = 1** paired happy-path — insufficient for statistical or performance conclusions
- Historical pilot JSON may show `tokens: "[REDACTED]"` (schema over-redaction); left immutable; future writes use `tokens: "N/A"`

## Open Questions

1. Stage 16 start?
2. Reportable trial count policy?
3. Public docs mention of measurement framework (HOLD)?

## Decisions Made

- ADR-027 (accepted at spec lock; implemented here)

## Future Work

Stage 16 — Human UX Regression (do not start until approved)

## Files Changed

- `apps/demo-eval/**`
- `pyproject.toml` 0.15.0
- `tests/**/demo_eval/**`
- Bible V00, V23, V24, V39, V40
- `.gitignore` / `research/experiments/`

## Bible Volumes Updated

V00, V23, V24, V39, V40

## Completeness Checklist

[x] Code implemented
[x] Tests written
[x] Tests passed
[x] Integration tests passed where applicable
[x] Security reviewed for this stage
[x] Performance considered
[x] API docs N/A
[x] Architecture docs updated (eval)
[x] Data docs N/A (file store)
[x] Bible updated
[x] Decision log updated
[x] Change log updated
[x] Known limitations recorded
[x] TODOs recorded
[x] Open questions recorded
[x] CURRENT_STATE.md updated
[x] Stage completion report generated

## Artifact Visibility

### PUBLIC ARTIFACTS

- Optional later narrative that a measurement harness exists — **HOLD**

### PRIVATE ARTIFACTS

- `apps/demo-eval/**`, tests, raw experiment JSON

### INTERNAL ARTIFACTS

- V24 methodology/results, ADR-027, completion record

### SECRETS CHECK

- Date: 2026-08-09
- Outcome: PASS
- Notes: redaction tests; experiment payloads gitignored; no tokens in sample run

### PUBLICATION RECOMMENDATION

**HOLD** / **DO_NOT_PUBLISH_CODE**

## Status

COMPLETE

## Stop Line

Stage 15 COMPLETE. Awaiting review before Stage 16.
