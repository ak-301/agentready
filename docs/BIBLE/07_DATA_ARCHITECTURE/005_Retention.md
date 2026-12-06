# Retention Policies — MVP

**No fabricated compliance certifications.** Retention is operational guidance until Legal Stage 34.

| Data class | MVP retention guidance | Notes |
|------------|------------------------|-------|
| `audit_events` | Retain ≥ 90 days | May extend for customers later |
| `approvals` | Retain ≥ 30 days after terminal state | Needed for dispute/debug |
| `executions` | Retain ≥ 90 days | Align with audit |
| `idempotency_keys` | Retain ≥ 24 hours; SHOULD ≤ 7 days | Enough for retries |
| `agent_credentials` hashes | Until revoked + grace | Rotate on suspect leak |
| `demo_bookings` | Indefinite for demo | Not production CRM |
| PII in `users.email` | Minimize; demo only | Redact in logs |

## Deletion

- MVP MAY use manual/admin scripts; automated GC job is Stage 20+.
- Agent API MUST NOT delete audit events.

## Backups

See Volume 27 — backup testing required before production (Stage 20/30).
