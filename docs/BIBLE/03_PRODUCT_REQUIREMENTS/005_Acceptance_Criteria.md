# Acceptance Criteria — MVP

Criteria are testable. Implementation comes in later stages; these define “done” for the MVP product slice.

---

## AC-Discovery

1. Given a valid agent credential for the demo business, when the agent requests discovery, then capabilities for services/availability/booking are returned with schemas.
2. Given a disabled capability, when discovery runs, then that capability is omitted or marked disabled and cannot be executed.

## AC-Read / Discover

3. Agent can retrieve at least one service as structured JSON (id, name, duration/price fields as modeled).
4. Agent can retrieve availability slots for a valid service+date query.
5. Availability response does not create a booking.

## AC-Policy & Approval

6. `book_appointment` without approval returns policy outcome REQUIRES_APPROVAL or DENY equivalent that prevents commit — **no booking row/commit**.
7. Preparing a booking creates an approval in `PENDING` with `approval_id`, expiry, and parameter digest.
8. User APPROVE transitions approval to `APPROVED`.
9. User REJECT leaves no booking committed.
10. Expired approval cannot execute.
11. Execute with altered parameters (digest mismatch) fails; no booking.
12. Client field `approved=true` without valid `approval_id` fails.

## AC-Execute

13. After valid APPROVED approval, execute books the appointment and returns confirmation id/status.
14. Re-check: if slot no longer available at execute, booking fails with structured error; approval cannot be reused unsafely.
15. Duplicate execute with same idempotency key does not create two bookings.

## AC-Deny list

16. Payment-like and account-change actions are unavailable/DENY in MVP.

## AC-Security / tenancy

17. Agent credential for Business A cannot read/execute Business B resources.
18. Audit log contains policy decision and execution/denial for booking attempts.

## AC-Human site

19. Demo human website pages used for the human journey remain usable without AgentReady UI replacement (no “AI website” redesign requirement).
20. If AgentReady API is stopped, human site pages still load (fail-safe smoke check).

## AC-Errors

21. Errors include stable machine codes and human-safe messages; no stack traces or foreign tenant data.
