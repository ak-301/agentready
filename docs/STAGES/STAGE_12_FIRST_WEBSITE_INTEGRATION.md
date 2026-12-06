# Stage 12 — First Website Integration

Work this stage only when it is the next approved item in `CURRENT_STATE.md`. Do not combine with later stages.

## Prerequisites

1. Read `ENGINEERING.md`
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Confirm this stage matches the next approved stage
4. If mismatched, stop and reconcile state

## Goal

Integrate one website path for appointment booking.

## Constraints

- Human website must not be replaced or visually altered
- Additive agent layer only
- No scope from later stages
- Do not invent benchmarks, customer quotes, or compliance claims
- A feature is complete only with tests (if code), security review notes, and documentation updates
- Implement the smallest vertical slice that satisfies the goal
- Write tests for the happy path and key deny/failure paths

## Required work

- [x] WordPress plugin OR controlled demo salon site
- [x] adapter to gateway
- [x] discover/services/availability/book/cancel
- [x] verify human UI unchanged

Notes: Controlled demo site chosen (not WP). Cancel = human-site cancel; agent cancel deferred.

## Documentation volumes to update

- Volume 17
- Volume 18
- Volume 19
- Volume 00 (`CURRENT_STATE.md`, index if needed)
- Volume 39 (ADRs if decisions made)
- Volume 40 (change log entry)

## Out of scope

- Anything belonging to later stages
- Payments, healthcare, banking, Kubernetes-for-prestige, universal website support
- Speculative documentation that is not grounded in decisions or implementation

## Deliverables

1. Concrete artifacts for this stage (docs and/or code)
2. Updated Bible volumes listed above
3. Stage completion record
4. Clear open questions needing product/owner decisions


## Definition of done

```text
[x] Work items above completed
[x] Code implemented (if applicable)
[x] Tests written (if applicable)
[x] Tests passed
[x] Integration tests passed where applicable
[x] Security reviewed for this stage
[x] Performance considered
[x] API docs updated (if applicable)
[x] Architecture docs updated (if applicable)
[x] Data docs updated (if applicable)
[x] Engineering Bible volumes updated
[x] Decision log updated (ADRs for non-trivial decisions)
[x] Change log entry added under docs/BIBLE/40_CHANGE_LOG/
[x] Known limitations recorded
[x] TODOs recorded
[x] Open questions recorded
[x] docs/BIBLE/00_INDEX/CURRENT_STATE.md updated
[x] Stage completion record written using docs/TEMPLATES/STAGE_COMPLETION.md
[x] Repository remains understandable
```

Stage 12 COMPLETE. Wait for review before starting Stage 13.

