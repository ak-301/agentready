# Research Paper Timing Decision

**Date:** 2026-08-08  
**Question:** Pursue a research/benchmark paper **now** vs **after Stage 13** end-to-end demo?  
**ADR:** ADR-008 (after this analysis)

---

## Alternatives

| ID | Option |
|----|--------|
| R1 | Start formal paper writing / claim-making now (Stage 1–2) |
| R2 | Prepare research infra now (questions, methodology, logging), write paper after Stage 13–15 empirical results |
| R3 | Defer all research framing until after fundraising/product launch |

---

## Epistemic inventory

**FACTS**
- No AgentReady vs browser-agent measured results exist yet (`CURRENT_STATE.md`).
- Research questions and methodology *sketch* already exist (`001_Research_Questions.md`, `002_Methodology.md`).
- Stage 13–15 in the stage map are explicitly where E2E demo + evaluation harness live.

**ASSUMPTIONS**
- A paper without measurements will not be taken seriously by technical readers.
- Methodology can be refined before data collection without writing the full paper.

**HYPOTHESES**
- H-R1: Post-demo papers that include before/after metrics are more valuable than speculative position papers alone.
- H-R2: Early over-claiming creates reputational risk.

**UNKNOWNs**
- Target venue (workshop vs journal vs thesis chapter).
- Advisor/university constraints and deadlines (not specified in repo).
- Whether a short position paper on AAS is useful before data (possible, but separate from benchmark paper).

---

## Comparison

| Dimension | R1 Now | R2 After Stage 13–15 | R3 Defer entirely |
|-----------|--------|----------------------|-------------------|
| Evidence quality | L | H | N/A |
| Risk of fabrication pressure | H | L | L |
| Alignment with stage map | L | H | L |
| University optionality | M | H | L |
| Distraction from MVP build | H | M | L |

---

## Decision

**Choose R2:** Keep research questions/methodology alive now; **write the benchmark paper after Stage 13–15** when measurements exist.

Optional: a short *non-empirical* AAS design note can proceed in Stage 3 without pretending it is an evaluation paper.

## Rejected

- **R1:** Would force narrative without data; violates evidence rules.
- **R3:** Throws away research track and Stage 1 questions already invested.

## Revisit if

- A hard university deadline requires a Stage-1-only submission → then submit a **design/position** paper clearly labeled non-empirical.
- Stage 13 is delayed >6 months → publish interim methodology + negative/pilot results rather than wait forever.
