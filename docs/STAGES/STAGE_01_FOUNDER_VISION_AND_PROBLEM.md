# Stage 01 — Founder Vision + Problem

Work this stage only when it is the next approved item in `CURRENT_STATE.md`. Do not combine with later stages.

## Prerequisites

1. Read `ENGINEERING.md`
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Confirm this stage matches the next approved stage
4. If mismatched, stop and reconcile state

## Goal

Establish why AgentReady exists before coding.

## Constraints

- Human website must not be replaced or visually altered
- Additive agent layer only
- No scope from later stages
- Do not invent benchmarks, customer quotes, or compliance claims
- A feature is complete only with tests (if code), security review notes, and documentation updates
- This stage is primarily documentation, research, or design — avoid unnecessary production code

## Required work

- [ ] Deepen vision/problem docs with research notes
- [ ] Competitive landscape draft with sources
- [ ] Customer segments + pain
- [ ] Why now + risks + assumptions
- [ ] Persona drafts
- [ ] Research questions

## Documentation volumes to update

- Volume 01
- Volume 02
- Volume 04
- Volume 29
- Volume 30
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
[ ] Work items above completed
[ ] Code implemented (if applicable)
[ ] Tests written (if applicable)
[ ] Tests passed
[ ] Integration tests passed where applicable
[ ] Security reviewed for this stage
[ ] Performance considered
[ ] API docs updated (if applicable)
[ ] Architecture docs updated (if applicable)
[ ] Data docs updated (if applicable)
[ ] Engineering Bible volumes updated
[ ] Decision log updated (ADRs for non-trivial decisions)
[ ] Change log entry added under docs/BIBLE/40_CHANGE_LOG/
[ ] Known limitations recorded
[ ] TODOs recorded
[ ] Open questions recorded
[ ] docs/BIBLE/00_INDEX/CURRENT_STATE.md updated
[ ] Stage completion record written using docs/TEMPLATES/STAGE_COMPLETION.md
[ ] Repository remains understandable
```

Then mark the stage complete and wait for review before starting Stage 2.

