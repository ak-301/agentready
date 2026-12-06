# Stage 1 Decision Framework

**Date:** 2026-08-08  
**Purpose:** Epistemic rules for closing Stage 1 open questions without treating prior recommendations as facts.

## Required loop

```text
Hypothesis → Research → Evidence → Compare alternatives → Decision → ADR
```

## Labeling rules (mandatory)

| Label | Meaning |
|-------|---------|
| **FACT** | Directly supported by a cited primary/secondary source or observable repo state |
| **ASSUMPTION** | Taken as true for planning; not yet evidenced; must be testable |
| **HYPOTHESIS** | Proposed causal/product claim to be tested |
| **UNKNOWN** | Not known; do not invent a number or quote to fill the gap |

## Forbidden

- Fabricating market statistics, demand, competitor capabilities, pricing, or research findings
- Treating earlier recommendations as decisions
- Writing an ADR before the comparison is written

## Stage 1 decisions in this pack

| # | Question | Analysis doc | ADR (after analysis) |
|---|----------|--------------|----------------------|
| 1 | Initial wedge / WordPress vs demo vs alternatives | `010_Wedge_Decision_Matrix.md` | ADR-007 |
| 2 | Research paper timing | `../29_RESEARCH/004_Paper_Timing_Decision.md` | ADR-008 |
| 3 | Product name | `../31_PRODUCT_STRATEGY/004_Naming_Decision.md` | ADR-009 |
| 4 | SMB-direct vs agency-first | `../33_GO_TO_MARKET/001_GTM_Wedge_Decision.md` | ADR-010 |
| 5 | AAS vs product external lead | `../31_PRODUCT_STRATEGY/005_External_Positioning_Decision.md` | ADR-011 |

## Summary artifact

`../00_INDEX/STAGE_1_DECISION_SUMMARY.md`
