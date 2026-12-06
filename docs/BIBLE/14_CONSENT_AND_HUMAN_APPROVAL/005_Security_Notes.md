# Approval — Security Notes (Stage 11)

| Topic | Stance |
|-------|--------|
| Platform-issued only | Client-minted approval objects rejected at validation |
| LLM | Never decides consent |
| Binding | Digest + agent + org + action re-checked at EXECUTE |
| Replay | Layered (ADR-026): same Idempotency-Key → AE idempotent replay; new key after EXECUTED → adapter `APPROVAL_REPLAY` |
| Pending | Cannot execute until human APPROVE |
| Fail closed | Missing/invalid/expired/rejected → deny |

## TODOs

- Approver AuthN + approval UX channel
- Persist approvals in Postgres
- Richer TTL config per action risk
