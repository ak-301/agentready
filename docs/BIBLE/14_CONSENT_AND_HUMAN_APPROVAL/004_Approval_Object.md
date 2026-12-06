# Approval Object

**Status:** Stage 11 (`agentready_approval`)

## Fields (runtime)

| Field | Purpose |
|-------|---------|
| `approval_id` | Platform-issued id (`apr_…`) |
| `user_id` | Bound approver/principal |
| `agent_id` | Requesting agent |
| `organization_id` | Tenant |
| `requested_action` | Execute action (`book_appointment`) |
| `params` / `parameter_digest` | Canonical binding |
| `risk_level` | Metadata |
| `created_at` / `expires_at` | Lifecycle |
| `status` | State machine |
| `decision_at` / `decided_by_user_id` | Human decision |

## States

`PENDING` → `APPROVED` | `REJECTED` | `EXPIRED` | `CANCELLED`  
`APPROVED` → `EXECUTED` | `FAILED` | `EXPIRED`

## Privacy

Prefer digests + redaction in logs/UI. Do not expose unnecessary sensitive fields.
