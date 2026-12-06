# 2026-08-09 — Stage 15 results-schema cleanup

- **Stage:** 15 (cleanup only — not a new stage)
- **Date:** 2026-08-09
- **Reason:** Preserve LLM metric metadata `tokens: "N/A"` under redaction without weakening secret redaction

## Changes

- `demo_eval.redact`: whitelist metric keys `tokens` / `model_calls` / `llm_cost` when value is `"N/A"`; still redact real credentials
- Docs: pilot/harness-validation labeling (n=1); historical experiment JSON left immutable
- Tests extended for N/A preservation
- No new trials; no Stage 16; no public publish

## Architecture impact

None

## Security impact

Secret redaction preserved; metric N/A no longer over-redacted

## Migration required

None (historical `cmp_52093c54242f` files unchanged)
