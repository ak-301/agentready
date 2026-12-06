# Volume 14 — Consent & Human Approval

**Status:** Seeded (Stage 11)  
**Code:** `services/approval-service/` (`agentready_approval`)

## Documents

| Doc | Status |
|-----|--------|
| [001_Autonomy_Levels.md](./001_Autonomy_Levels.md) | Existing |
| [002_Approval_Flow.md](./002_Approval_Flow.md) | Seeded (Stage 11) |
| [003_Expiration.md](./003_Expiration.md) | Seeded (Stage 11) |
| [004_Approval_Object.md](./004_Approval_Object.md) | Seeded (Stage 11) |
| [005_Security_Notes.md](./005_Security_Notes.md) | Seeded |

## Separation

- **Approval** = human consent for a scoped request
- Not AuthN, AuthZ grants, or Policy
- Platform-issued only; never trust client `approved=true`
