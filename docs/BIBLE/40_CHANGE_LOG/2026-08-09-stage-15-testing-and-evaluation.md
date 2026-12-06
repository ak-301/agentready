# 2026-08-09 — Stage 15 Testing + Evaluation

- **Stage:** 15
- **Date:** 2026-08-09
- **Reason:** Implement AgentReady vs scripted browser baseline evaluation harness (ADR-027)

## Changes

- Added `apps/demo-eval` harness, runners, comparison driver, CLI
- File-based results under `research/experiments/` with redaction
- Tests: unit/integration/security; **123 passed**
- Version 0.15.0

## Architecture impact

Additive measurement client only; control plane unchanged

## Security impact

No bypass; secrets redacted from results; lab approve fixture documented

## Migration required

None
