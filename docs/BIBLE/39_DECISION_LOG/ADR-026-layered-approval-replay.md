# ADR-026 — Layered Approval Replay Defense

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-020, ADR-023, Stage 14

## Context

After a successful `book_appointment`, a second execute with the same `approval_id` must not create another booking. Safe client retries with the **same** `Idempotency-Key` must still return the original result. Stage 14 needed an explicit, tested rule for this interaction.

## Decision

1. **Approval boundary** (`validate_for_execute`): if status is `EXECUTED`, **allow the request through** (log `APPROVAL_ALREADY_EXECUTED`) so Action Engine can serve same-key idempotent replays.
2. **Action Engine**: same `(org, action, Idempotency-Key)` + same param digest → return cached success (`idempotent_replay`).
3. **Business adapter** (final gate): if platform approval is already `EXECUTED` and execution was not short-circuited by idempotency → raise **`APPROVAL_REPLAY`** (HTTP 409).

Do **not** reject all `EXECUTED` approvals at the approval boundary — that would break legitimate idempotent retries.

## Consequences

- Clear layered defense; Stage 14 HTTP test covers new-key replay deny + same-key allow
- Adapter remains responsible for single-use booking commit semantics in the demo SoR

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Deny all EXECUTED at approval boundary | Breaks idempotent retry path |
| Rely only on idempotency keys | Attacker can pick a new key |

## Revisit if

Durable shared approval + idempotency stores change ordering; Approver UX adds explicit re-approve flows.
