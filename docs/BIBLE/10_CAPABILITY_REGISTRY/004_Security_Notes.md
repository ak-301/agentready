# Capability Registry — Security Notes (Stage 7)

| Topic | Stance |
|-------|--------|
| Untrusted agents | Discovery still requires gateway AuthN (fail-closed by default) |
| No AuthZ in registry | No authorize/evaluate/approve/execute methods |
| Hints ≠ grants | Discovery notices + `authorization: null` on actions |
| Tenant isolation | All APIs require `organization_id`; cross-tenant resolve returns empty/not found |
| Fail closed | Unprovisioned org → `ORGANIZATION_NOT_PROVISIONED`; disabled actions → `ACTION_NOT_FOUND` |
| LLM | Not used |

## TODOs

- Persist registry in Postgres (align with Volume 07 `organization_capabilities`)
- Filter discovery by agent grants once AuthZ exists (AAS: grants or documented public subset)
