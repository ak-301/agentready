# ADR-027 — Stage 15 Evaluation Harness

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-008, ADR-012, ADR-025, ADR-026, Stage 13–16, Stage 25

## Context

PRD and ADR-008 require empirical comparison of AgentReady’s structured agent path against a browser baseline before research-paper claims. Stage 13 recorded AgentReady step timings without a baseline. Stage 14 locked the threat model. Stage 15 must add a measurement framework without inventing numbers, weakening controls, or turning AgentReady into a browser-automation product.

## Decision

1. **Why evaluation is needed:** Enable honest task-success / latency / step / failure / approval / execution measurements for the controlled appointment-booking demonstration workflow.
2. **Arm A — AgentReady:** Demo agent → Gateway → AuthN → AuthZ → Policy → Approval → Action Engine → DemoBusinessAdapter → SoR → Audit. No control-plane bypass.
3. **Arm B — Browser baseline (MVP):** Deterministic scripted interactions against `apps/demo-business` as a black box. Measurement instrument only — **not** a product feature, **not** an LLM GUI agent (deferred).
4. **Metric schema:** Required: success/failure, elapsed time, step count, failure class, approval required, approval outcome, execution outcome. Optional tokens/model calls/LLM cost are **N/A** for the non-LLM demo (never invent; never coerce N/A → 0).
5. **Results storage:** File-based JSON under `research/experiments/`. No PostgreSQL migrations for eval. Not a second business SoR.
6. **Lab-only approval hook:** `ApprovalLifecycle.approve` in tests/harness remains a Stage 13-style **test fixture**, not production Approver UX. Agents cannot self-approve.
7. **AAS:** v0.1 unchanged. No protocol redesign in Stage 15.
8. **Security:** No injected grants/policy/approvals; no disabling controls for scores; never persist bearer tokens/credentials in experiment files; redaction required.
9. **Boundaries:** Stage 16 owns human UX/visual/SEO/perf regression. Stage 25 owns research paper. Stage 15 stores method + raw results only.
10. **Claims:** No production SLOs, customer quotes, or fabricated benchmarks.

## Consequences

- Clear, implementable Stage 15 MVP  
- Avoids product drift into browser automation / chatbots  
- Preserves fail-closed control plane integrity under measurement  

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| LLM GUI browser agent as Stage 15 baseline | Out of MVP; product-risk; deferred |
| Disable approval to “fairly” speed AgentReady arm | Violates ADR-012 / Stage 14 threat model |
| Postgres eval tables in Stage 15 | Unnecessary; research files suffice |
| Silent AAS changes for metrics | Protocol stability |

## Revisit if

Founder authorizes an LLM GUI baseline as a separate experiment arm; or Stage 25 needs aggregate publication rules.
