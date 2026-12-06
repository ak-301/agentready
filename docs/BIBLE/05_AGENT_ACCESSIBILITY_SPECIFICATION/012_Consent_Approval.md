# Consent and Approval (AAS v0.1)

## Definitions

- **Business authorization:** what the business policy allows.
- **User consent / approval:** what the user approved for a scoped request.
- **Agent identity:** who requested.

These MUST remain distinct.

## Approval object

An approval MUST include:

- `approval_id`
- `business_id`
- `agent_id` (or operator binding)
- `user_id` (when user-principal flows are used; MVP demo MUST bind an approver identity)
- `requested_action`
- `parameter_digest` (or equivalent canonical binding)
- `created_at`
- `expires_at`
- `status`

SHOULD include: `requested_resource`, `risk_level`.

## States

`PENDING` | `APPROVED` | `REJECTED` | `EXPIRED` | `CANCELLED` | `EXECUTED` | `FAILED`

## Requirements

1. Approvals MUST be platform-issued. Client-minted approvals MUST be rejected.
2. Approvals MUST expire (`expires_at`).
3. EXECUTE MUST re-validate: status=`APPROVED`, not expired, digest matches canonical params, agent/business binding matches.
4. An approval MUST NOT authorize a different action or altered parameters.
5. After successful execute, approval MUST transition to `EXECUTED` (or equivalent single-use semantics).
6. Replay of an `EXECUTED`/`EXPIRED`/`REJECTED` approval MUST fail.
7. Approval UIs and logs MUST minimize sensitive data.

## MVP booking

`prepare_booking` (or equivalent) MUST create/return approval material for the intended booking.  
`book_appointment` MUST require a valid approval binding.
