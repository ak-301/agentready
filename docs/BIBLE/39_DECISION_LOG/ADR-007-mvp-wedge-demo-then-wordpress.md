# ADR-007 — MVP Wedge and Demo→WordPress Sequencing

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Supersedes:** ADR-006
- **Evidence:** `docs/BIBLE/02_PROBLEM_AND_MARKET/010_Wedge_Decision_Matrix.md`

## Context

Open question: WordPress vs controlled demo site first, in the context of choosing an initial wedge. Prior ADR-006 leaned commercial WordPress too early relative to a full weighted matrix. Stage 1 requires comparison of ≥3 approaches with FACT/ASSUMPTION/HYPOTHESIS/UNKNOWN labels.

Candidates scored: W1 controlled demo, W2 WordPress + booking plugin, W3 API-native scheduler (Calendly/Square).

## Decision

1. **Workflow:** Appointment booking (availability → approval → book/cancel). Not salon-exclusive.
2. **First engineering/research path:** Controlled demo site (W1) to reach measurable E2E demo and UX non-regression.
3. **First commercial integration target:** WordPress + one booking plugin (W2), after core is proven (or thin-parallel, but not blocking first measurement).
4. **Not v1 core wedge:** API-native Calendly/Square (W3) — later adapters only.

## Consequences

- Stages 12–16 prioritize demo site proof alongside/before production WP plugin completeness.
- Stage 12 still plans WP adapter work as the commercial path.
- Salons may be used as demo aesthetics/ICP example without locking vertical.
- Stage 2 PRD must cite ADR-007 (not ADR-006).

## Alternatives rejected

- WP-first engineering as the blocker to first benchmark
- Scheduler-API-first as the company MVP
- Salon-only / Wix-first (not selected; monitor)
- E-commerce checkout / universal websites

## Revisit triggers

Listed in `010_Wedge_Decision_Matrix.md` §6.
