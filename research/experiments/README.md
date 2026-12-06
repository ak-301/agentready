# Research experiments (Stage 15+)

Raw evaluation trial JSON/logs are written here during Stage 15 implementation.

**Classification:** PRIVATE / INTERNAL — do not publish to the public GitHub repository.

**Rules (ADR-027):**

- File-based results only (no Postgres eval migrations in Stage 15)
- Never persist bearer tokens, passwords, private keys, or secrets
- Use redaction and ephemeral test credentials
- For non-LLM Stage 15 demo: `tokens` / `model_calls` / `llm_cost` = **`"N/A"`** (not `0`, not estimates)

## Pilot / harness validation (immutable historical run)

Run id: `cmp_52093c54242f` (local, 2026-08-10 UTC)

The initial Stage 15 run is a **pilot/harness-validation** experiment with **one paired happy-path trial**. It is **not** sufficient for statistical or performance conclusions.

Stage 15 results must **not** be interpreted as production benchmarks, customer evidence, SLOs, or proof that AgentReady is faster or better than browser-based interaction in general.

### Factual paired happy-path result (n = 1)

| Arm | Success | total_elapsed_ms | interaction_step_count |
|-----|---------|-----------------:|------------------------:|
| AgentReady | 1/1 | 12.528 | 8 |
| Browser baseline | 1/1 | 5.38 | 6 |

Do **not** advertise a performance advantage/disadvantage from this single pair.

The deny-without-approval AgentReady trial is a **control-plane/security validation**, not a paired baseline comparison.

### Schema note (cleanup 2026-08-09)

Historical JSON for `cmp_52093c54242f` may show `tokens: "[REDACTED]"` because early redaction treated any key containing `token` as secret. That artifact was **left unchanged** (immutable experiment provenance). Measured times/success/steps were not altered.

**Future writes** preserve metric metadata `tokens: "N/A"` while continuing to redact real credentials (`agent_token`, `access_token`, bearer values, etc.).

Payloads matching `research/experiments/**` (except this README and `.gitkeep`) are gitignored.
