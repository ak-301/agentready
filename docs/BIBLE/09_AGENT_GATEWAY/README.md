# Volume 09 — Agent Gateway

**Status:** Seeded (Stage 6)  
**Code:** `services/gateway/` (`agentready_gateway`)

## Purpose

Documents the Agent Gateway — the REST transport binding into the AgentReady control plane. Gateway is not a booking product; it routes capability/action requests through security boundaries.

## Documents

| Doc | Status |
|-----|--------|
| [001_Overview.md](./001_Overview.md) | Seeded |
| [002_Request_Pipeline.md](./002_Request_Pipeline.md) | Seeded |
| [003_Validation.md](./003_Validation.md) | Seeded |
| [004_Rate_Limiting.md](./004_Rate_Limiting.md) | Seeded |
| [005_Security_Notes.md](./005_Security_Notes.md) | Seeded |

## Related

- AAS Volume 05 (normative above transport)
- Volume 08 (REST binding)
- ADR-018 (gateway pipeline + fail-closed defaults)
