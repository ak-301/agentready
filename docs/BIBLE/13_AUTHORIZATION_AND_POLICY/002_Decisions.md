# Decisions (AuthZ / Policy)

**Status:** Stage 10

| Code | Layer | Meaning |
|------|-------|---------|
| `PERMISSION_GRANTED` | AuthZ | Grant allow present |
| `PERMISSION_DENIED` | AuthZ | Missing/deny grant |
| `DEFAULT_POLICY` | Policy | AAS MVP code default used |
| `POLICY_RULE` | Policy | Tenant override rule used |
| `HIGH_RISK_DENIED` | Policy | MVP high-risk deny |
| `NO_DEFAULT_POLICY` | Policy | Unknown action → DENY |
| `POLICY_DENIED` | Gateway | Policy decision DENY surfaced to client |

Client-supplied `policy` / `permissions` / `grants` are rejected at validation (`FORBIDDEN_CLIENT_AUTHORITY`).
