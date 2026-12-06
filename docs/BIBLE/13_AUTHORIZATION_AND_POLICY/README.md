# Volume 13 — Authorization & Policy

**Status:** Seeded (Stage 10)  
**Code:** `services/policy-engine/` (`agentready_policy`)

## Documents

| Doc | Status |
|-----|--------|
| [001_Policy_Model.md](./001_Policy_Model.md) | Seeded |
| [002_Decisions.md](./002_Decisions.md) | Seeded |
| [003_Examples.md](./003_Examples.md) | Seeded |
| [004_Access_Levels.md](./004_Access_Levels.md) | Existing (access levels) |
| [005_Permission_Center.md](./005_Permission_Center.md) | Deferred (not Stage 10) |
| [006_Security_Notes.md](./006_Security_Notes.md) | Seeded |

## Separation

- **AuthZ (grants):** Does this agent have permission to request this action?
- **Policy:** ALLOW / DENY / REQUIRES_APPROVAL for this request?

Neither is AuthN. Neither is an LLM. Neither is the Approval Service.
