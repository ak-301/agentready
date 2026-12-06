# Policy Model (Stage 10)

**Status:** Implemented (runtime)  
**ADR:** ADR-022

## AuthZ model (grants)

`permissions`-shaped records: `(organization_id, agent_id, action_name, effect)`.

- `allow` — agent may request the action (policy still applies)
- `deny` — explicit AuthZ deny
- Missing grant → fail closed `PERMISSION_DENIED`

Read grants MUST NOT imply EXECUTE grants (separate action names).

## Policy model

Platform evaluation returns exactly one of:

| Decision | Meaning |
|----------|---------|
| ALLOW | Proceed (approval still if required by action/policy) |
| DENY | Stop |
| REQUIRES_APPROVAL | Approval boundary required before Action Engine |

### Defaults (AAS MVP)

- Discovery/read/prepare actions → `ALLOW`
- `book_appointment` → `REQUIRES_APPROVAL`
- Unknown / high-risk (`payment*`, etc.) → `DENY`

Optional per-tenant override rules by priority (in-memory Stage 10).

## Evaluation order

```text
AuthN → AuthZ(grants) → Policy → (Approval if required) → Action Engine → Audit
```

Every AuthZ and Policy decision is recorded in `DecisionLog`.
