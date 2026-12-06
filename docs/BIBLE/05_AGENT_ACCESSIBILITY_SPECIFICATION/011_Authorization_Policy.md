# Authorization and Policy (AAS v0.1)

## Separation

| Step | Question |
|------|----------|
| Authentication | Who is the agent? |
| Authorization (grants) | What permissions exist? |
| Policy | ALLOW / DENY / REQUIRES_APPROVAL for this request? |

## Requirements

1. Authorization and policy MUST be evaluated server-side.
2. Implementations MUST NOT accept client-supplied policy decisions or permission assertions.
3. Read/discover grants MUST NOT imply EXECUTE grants.
4. Policy evaluation MUST return exactly one of `ALLOW`, `DENY`, `REQUIRES_APPROVAL`.
5. On uncertainty (missing tenant, unknown action, corrupt policy), implementations MUST `DENY` (fail closed).
6. For `REQUIRES_APPROVAL`, implementations MUST NOT perform the Level 4 side effect until a valid approval binding is presented and re-validated at execute time.
7. Cross-tenant attempts MUST `DENY`.
8. MVP: `book_appointment` EXECUTE MUST evaluate to `REQUIRES_APPROVAL` unless an approval is already being consumed as part of a documented two-step protocol — i.e., final commit MUST NOT occur without approval.
9. High-risk actions (payments, account deletion, etc.) MUST be absent or `DENY` in MVP profile.

## Evaluation order (normative intent)

Authenticate → resolve tenant → authorize grants → validate schema → policy decide → (approval) → execute checks → execute → audit.
