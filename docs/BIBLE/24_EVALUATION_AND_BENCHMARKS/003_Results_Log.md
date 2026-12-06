# 003 Results Log

**Status:** Active (Stage 15)

## Storage

- Directory: `research/experiments/`  
- Format: JSON trials/runs  
- Classification: PRIVATE / INTERNAL — gitignored payloads; do not publish to public GitHub  

## Pilot / harness validation

The initial Stage 15 run is a **pilot/harness-validation** experiment with **one paired happy-path trial** (`n = 1`). It is **not** sufficient for statistical or performance conclusions.

Stage 15 results must **not** be interpreted as production benchmarks, customer evidence, SLOs, or proof that AgentReady is faster or better than browser-based interaction in general.

### Factual paired happy-path result (run `cmp_52093c54242f`)

| Arm | Success | total_elapsed_ms | steps |
|-----|---------|-----------------:|------:|
| AgentReady | 1/1 | 12.528 | 8 |
| Browser baseline | 1/1 | 5.38 | 6 |

Deny-without-approve AgentReady trial = control-plane/security validation only (not paired baseline).

### Schema cleanup (2026-08-09)

Historical files may show `tokens: "[REDACTED]"` due to over-broad key matching. Those files were **not rewritten**. Future runs persist `tokens` / `model_calls` / `llm_cost` as **`"N/A"`** for the non-LLM demo; real secrets remain redacted.

See `research/experiments/README.md` and ADR-027.
