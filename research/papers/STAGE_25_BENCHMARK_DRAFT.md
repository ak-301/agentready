# Stage 25 — Research / Benchmark Draft (honest)

**Status:** Draft from measured demo evidence only  
**Date:** 2026-12-06  
**Classification:** INTERNAL

## Hypothesis

A structured AgentReady control path can complete the controlled appointment-booking demonstration workflow with explicit AuthN→AuthZ→Policy→Approval, while a deterministic scripted browser baseline against the same demo human site can also complete booking — enabling fair measurement of steps/latency without inventing production claims.

## Methodology

See ADR-027 and Volume 24. Arms: AgentReady vs scripted browser baseline. Non-LLM demo → tokens/model_calls/llm_cost = N/A.

## Test site

Cedar & Co. controlled demo (`apps/demo-business`) + AgentReady gateway demo pair.

## Baseline

Deterministic scripted HTTP against human site (not LLM GUI agent).

## Experiments

Stage 15 pilot run `cmp_52093c54242f` (n=1 paired happy-path).

## Results (measured)

| Arm | Success | total_elapsed_ms | steps |
|-----|---------|-----------------:|------:|
| AgentReady | 1/1 | 12.528 | 8 |
| Browser baseline | 1/1 | 5.38 | 6 |

Deny-without-approve AgentReady trial failed closed (control validation).

## Limitations

- n=1; not statistical
- In-process TestClient; not production network
- Lab approve fixture ≠ Approver UX
- Scripted baseline ≠ LLM browser agent
- Demo site cleaner than real SMB sites

## Future work

Larger N, Approver UX latency, WordPress integration empirics, Stage 21 load profiles on networked staging.

**Do not cite these timings as production benchmarks or customer evidence.**
