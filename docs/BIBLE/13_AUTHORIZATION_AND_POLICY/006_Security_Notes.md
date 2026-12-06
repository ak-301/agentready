# AuthZ / Policy — Security Notes (Stage 10)

| Topic | Stance |
|-------|--------|
| LLM | Not used for AuthZ or Policy |
| Client claims | Rejected at validation |
| Fail closed | No grant → deny; unknown action → policy DENY |
| Separation | AuthN ≠ AuthZ ≠ Policy ≠ Approval |
| Logging | Every AuthZ/Policy decision recorded |
| Permission Center | Not built (Stage later) |

## TODOs

- Persist grants/rules in Postgres
- Grant-filtered discovery (AAS)
- Richer reason codes for agents
