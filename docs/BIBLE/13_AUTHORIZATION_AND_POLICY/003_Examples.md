# Examples (Stage 10)

## Happy path — list services

1. Valid bearer + nonce (AuthN)
2. Grant `list_services` allow (AuthZ)
3. Policy default ALLOW
4. Action Engine returns services

## Deny — no grant

AuthN succeeds → AuthZ `PERMISSION_DENIED` (403). Policy not evaluated.

## Requires approval — book

AuthN + grant `book_appointment` → Policy `REQUIRES_APPROVAL` → Approval boundary (Stage 11 full service; Stage 8 DemoApprovalGate may bind demos) → Action Engine only if approval validated.

## Override deny

Grant present but tenant policy rule DENY with high priority → `POLICY_DENIED`.
