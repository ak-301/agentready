# Stage 15 — Testing + Evaluation

Work this stage only when it is the next approved item in `CURRENT_STATE.md`. Do not combine with later stages.

**Normative decisions:** ADR-027  
**Scope review:** COMPLETE (2026-08-09)  
**Implementation:** AUTHORIZED — begin only after explicit `START STAGE 15 IMPLEMENTATION`

## Prerequisites

1. Read `ENGINEERING.md`
2. Read `docs/BIBLE/00_INDEX/CURRENT_STATE.md`
3. Read ADR-027
4. Confirm this stage matches the next approved stage
5. If mismatched, stop and reconcile state

## Goal

Build an **evaluation framework** that compares:

- **Arm A — AgentReady** structured control path  
- **Arm B — deterministic scripted browser baseline** against `apps/demo-business`

on the same controlled task family: **appointment booking** (first AAS demonstration workflow only).

Collect honest metrics. Store raw results. **Do not invent numbers.**

## Locked baseline (MVP)

> **Stage 15 MVP uses a deterministic scripted browser baseline against the controlled demo-business human site. An LLM GUI/browser agent is explicitly deferred.**

The baseline is a **controlled measurement instrument**. It is **not**:

- an AgentReady product feature  
- a browser automation product  
- an LLM GUI agent  
- a customer-facing product  
- an autonomous agent  

## Experiment arms

### Arm A — AgentReady

```text
Demo Agent
  → Gateway → AuthN → AuthZ → Policy → Approval
  → Action Engine → DemoBusinessAdapter → Business SoR
  → Audit
```

- Must use the existing control pipeline  
- **No** Agent → Adapter shortcut  
- **No** Agent → Business SoR shortcut  
- **No** client-injected grants, permissions, policy decisions, approvals, or execution authority  
- **No** disabling security controls to improve scores  
- Approval remains required  
- Lab-only `ApprovalLifecycle.approve` hook (Stage 13 pattern) is a **test fixture**, not production Approver UX  

### Arm B — Browser baseline

```text
Deterministic scripted interaction
  → existing human-facing demo-business website (black box)
```

- Interacts with the human site only  
- Must not bypass or weaken Arm A architecture  

## Constraints

- Human website must not be replaced or visually altered  
- Additive agent layer only  
- No scope from later stages (see Out of scope)  
- Do not invent benchmarks, customer quotes, or compliance claims  
- AAS v0.1 unchanged  
- No PostgreSQL migrations for evaluation storage  

## Required work

- [x] Evaluation harness (metric schema + runners + comparison driver)
- [x] Arm A trial runner (reuse demo agent / control plane)
- [x] Arm B deterministic scripted baseline against `apps/demo-business`
- [x] Metrics (see Metric policy)
- [x] File-based results under `research/experiments/` (JSON)
- [x] Redaction: never persist bearer tokens / secrets in results
- [x] Tests for harness + regression of existing suites
- [x] Volume 23 / 24 documentation; no invented numbers

## Metric policy

### Required (honest measurement)

| Metric | Notes |
|--------|--------|
| task success / failure | boolean + reason |
| total elapsed time | wall-clock |
| interaction / step count | countable steps |
| failure class | e.g. auth, policy, approval, slot, baseline |
| approval required | boolean |
| approval outcome | pending/approved/rejected/N/A |
| execution outcome | success/denied/error |

### Optional (only if truly applicable)

| Metric | Stage 15 non-LLM AgentReady demo |
|--------|----------------------------------|
| tokens | **N/A** — do not invent; do not coerce to `0` |
| model calls | **N/A** |
| LLM cost | **N/A** |

## Results storage

- Path: `research/experiments/`  
- Format: structured JSON per trial/run  
- Enough metadata to understand/reproduce the trial  
- Research infrastructure only — **not** AgentReady business persistence  
- Classification: **PRIVATE / INTERNAL** — do not publish to public GitHub  
- `.gitignore` must exclude raw experiment payloads that could hold secrets  

## Documentation volumes to update (during implementation)

- Volume 23  
- Volume 24  
- Volume 00 (`CURRENT_STATE.md`, index if needed)  
- Volume 39 (ADR-027 already accepted at authorization)  
- Volume 40 (change log entry for implementation completion)

## Out of scope

- WordPress; second business integration  
- Production deployment; cloud; Kubernetes  
- Payments; healthcare; banking  
- Unrestricted autonomy; self-approval  
- Human UX visual / SEO / performance regression (**Stage 16**)  
- Research paper writing (**Stage 25**)  
- Observability / dashboard productization  
- AAS protocol redesign  
- Durable PostgreSQL evaluation storage  
- LLM GUI / browser agent baseline  

## Deliverables

1. Harness + runners + raw results (implementation phase)  
2. Updated Bible volumes listed above  
3. Stage completion record (with artifact visibility)  
4. Open questions needing product/owner decisions  

## Definition of done

```text
[ ] Work items above completed
[ ] Code implemented
[ ] Tests written
[ ] Tests passed
[ ] Integration tests passed where applicable
[ ] Security reviewed for this stage (no bypass; no secrets in results)
[ ] Performance considered (measurement only; no SLO invention)
[ ] API docs updated (if applicable)
[ ] Architecture docs updated (if applicable)
[ ] Data docs updated (if applicable)
[ ] Engineering Bible volumes updated
[ ] Decision log updated (ADR-027)
[ ] Change log entry added under docs/BIBLE/40_CHANGE_LOG/
[ ] Known limitations recorded
[ ] TODOs recorded
[ ] Open questions recorded
[ ] docs/BIBLE/00_INDEX/CURRENT_STATE.md updated
[ ] Stage completion record written using docs/TEMPLATES/STAGE_COMPLETION.md
[ ] Publication: HOLD / DO_NOT_PUBLISH_CODE
[ ] Repository remains understandable
```

Then mark the stage complete and wait for review before starting Stage 16.

## Status

**COMPLETE** — 2026-08-09. See `completions/STAGE_15_COMPLETION.md`.  
Implementation was started only after `START STAGE 15 IMPLEMENTATION`.
