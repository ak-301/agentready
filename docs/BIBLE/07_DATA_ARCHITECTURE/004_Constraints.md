# Constraints and Indexes — MVP

## Foreign keys

All `organization_id` FKs → `organizations(id)` ON DELETE RESTRICT (prefer disable over hard cascade in product; seed scripts may truncate carefully).

`approvals.agent_id` → `agents(id)`  
`approvals.user_id` → `users(id)`  
`executions.approval_id` → `approvals(id)`  
`demo_bookings.service_id` → `demo_services(id)`  
`agent_credentials.agent_id` → `agents(id)`

## Check constraints (recommended)

- `approvals.status` ∈ known set
- `permissions.effect` ∈ (`allow`,`deny`)
- `policy_rules.decision` ∈ (`allow`,`deny`,`requires_approval`)
- `executions.status` ∈ (`success`,`failed`)
- `demo_bookings.end_at` > `demo_bookings.start_at`

## Unique constraints

- `permissions (organization_id, agent_id, action_name)`
- `organization_capabilities (organization_id, capability_name)`
- `idempotency_keys (organization_id, action_name, idempotency_key)`
- `agent_credentials.token_hash` unique globally (or per org)

## Indexes (initial)

| Index | Purpose |
|-------|---------|
| `approvals (organization_id, status, expires_at)` | expiry sweeps / pending lists |
| `approvals (organization_id, id)` | PK already; ensure tenant filters |
| `audit_events (organization_id, created_at DESC)` | tenant audit queries |
| `audit_events (correlation_id)` | trace lookup |
| `executions (organization_id, created_at DESC)` | recent executions |
| `demo_bookings (organization_id, service_id, start_at)` | availability calc |
| `agents (organization_id, status)` | active agents |
| `agent_credentials (token_hash)` | auth lookup |

## Application-level invariants

1. Never query tenant tables without `organization_id` predicate from auth context.
2. Approval digest MUST be computed from canonical JSON serialization (document algorithm in Stage 11).
3. Audit rows are insert-only from app role; DB role SHOULD lack UPDATE/DELETE on `audit_events` in staging/prod (Stage 20).
