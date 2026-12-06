# Human Approval Flow

**Status:** Implemented (Stage 11 runtime)  
**ADR:** ADR-023

## MVP booking flow

1. Agent discovers / checks availability (Level 2) — Policy ALLOW
2. `prepare_booking` (Level 3) → Approval Service creates `PENDING` (TTL default 1h)
3. Human approves / rejects / cancels via ApprovalLifecycle API (UX channel TBD — open question)
4. `book_appointment` → Policy `REQUIRES_APPROVAL` → Approval validate (status, expiry, digest, agent/org) → Action Engine → `EXECUTED`
5. Audit: gateway request audit + `approval.*` events + DecisionLog `kind=approval`

## Rules

- Approval is **scoped** to action + parameter digest
- Earlier approval does **not** authorize unrelated actions
- Stale/expired approval cannot execute
- Parameter substitution after approval must fail
- Re-validate at EXECUTE (never trust prepare-time alone)
- AuthN → AuthZ → Policy → Approval → Execution → Audit remain separate
