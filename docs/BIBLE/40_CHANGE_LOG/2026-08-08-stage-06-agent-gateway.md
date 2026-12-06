# 2026-08-08 — Stage 06 Agent Gateway

- **Stage:** 6
- **Date:** 2026-08-08
- **Reason:** First control-plane code — FastAPI Agent Gateway skeleton with fail-closed security boundaries

## Changes

- `services/gateway` package `agentready_gateway` (pipeline, boundaries, REST v1 routes, envelopes)
- Root `pyproject.toml` + tests (unit/integration/security)
- Volume 09 seeded; Volume 08 OpenAPI note; Volume 23 test notes
- ADR-018 fail-closed gateway pipeline
- Renamed `apps/demo-salon` → `apps/demo-business`

## Architecture impact

Concrete request pipeline seams for Stages 7–12 without implementing those runtimes

## Security impact

Default deny via `COMPONENT_NOT_IMPLEMENTED`; client authority fields rejected; tenant mismatch enforced when AuthN is present

## Migration required

None (no DB yet)
