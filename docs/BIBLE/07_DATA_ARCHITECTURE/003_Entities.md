# Entities — MVP

Types are logical. IDs are UUID strings unless noted. Timestamps timestamptz.

---

## organizations

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | `business_id` |
| name | text | display |
| timezone | text | e.g. America/New_York |
| interface_version | text | default `1.0.0` |
| created_at | timestamptz | |
| updated_at | timestamptz | |

## websites

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| public_base_url | text | human site URL |
| created_at | timestamptz | |

MVP: one row for demo site.

## integrations

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| kind | text | `demo_adapter` |
| config_json | jsonb | non-secret config |
| status | text | `active` |
| created_at | timestamptz | |

## agents

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | `agent_id` |
| organization_id | uuid FK | |
| name | text | |
| operator_name | text | nullable |
| status | text | `active`/`revoked` |
| created_at | timestamptz | |

## agent_credentials

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| agent_id | uuid FK | |
| organization_id | uuid FK | denormalized tenant |
| token_hash | text | hash only |
| label | text | |
| expires_at | timestamptz | nullable |
| revoked_at | timestamptz | nullable |
| created_at | timestamptz | |

## users

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | approver/principal |
| organization_id | uuid FK | |
| email | text | demo identity |
| display_name | text | |
| role | text | `approver` |
| created_at | timestamptz | |

MVP auth for approver MAY be demo magic-link/simple token (Stage 11); store hash similarly if needed later.

## organization_capabilities

| Column | Type | Notes |
|--------|------|-------|
| organization_id | uuid FK | |
| capability_name | text | `services`,`availability`,`booking` |
| enabled | boolean | |
| PRIMARY KEY (organization_id, capability_name) | | |

## permissions

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| agent_id | uuid FK | |
| action_name | text | AAS action |
| effect | text | `allow` / `deny` |
| created_at | timestamptz | |

UNIQUE (organization_id, agent_id, action_name)

## policy_rules

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| action_name | text | |
| decision | text | `allow`/`deny`/`requires_approval` |
| priority | int | higher wins |
| created_at | timestamptz | |

If no row: use **code defaults** (`book_appointment` → requires_approval; reads → allow; payments → deny).

## approvals

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | `approval_id` |
| organization_id | uuid FK | |
| agent_id | uuid FK | |
| user_id | uuid FK | approver/principal |
| requested_action | text | `book_appointment` |
| requested_resource | text | nullable |
| params_json | jsonb | minimized |
| parameter_digest | text | canonical hash |
| risk_level | text | |
| status | text | PENDING/APPROVED/... |
| created_at | timestamptz | |
| expires_at | timestamptz | |
| decision_at | timestamptz | nullable |
| decided_by_user_id | uuid FK | nullable |

## executions

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| agent_id | uuid FK | |
| approval_id | uuid FK | nullable for pure ALLOW executes |
| action_name | text | |
| request_id | text | |
| correlation_id | text | |
| idempotency_key | text | nullable |
| status | text | `success`/`failed` |
| result_json | jsonb | minimized |
| error_code | text | nullable |
| created_at | timestamptz | |

## idempotency_keys

| Column | Type | Notes |
|--------|------|-------|
| organization_id | uuid | |
| action_name | text | |
| idempotency_key | text | |
| request_hash | text | |
| execution_id | uuid FK | nullable until complete |
| response_json | jsonb | cached response |
| created_at | timestamptz | |
| PRIMARY KEY (organization_id, action_name, idempotency_key) | | |

## audit_events

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | |
| organization_id | uuid FK | |
| agent_id | uuid | nullable |
| user_id | uuid | nullable |
| event_type | text | e.g. policy.decision, approval.created |
| action_name | text | nullable |
| request_id | text | |
| correlation_id | text | |
| payload_json | jsonb | redacted |
| created_at | timestamptz | |

Append-oriented; no agent update/delete API.

## demo_services

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | `service_id` |
| organization_id | uuid FK | |
| name | text | |
| duration_minutes | int | |
| price_cents | int | nullable |
| currency | char(3) | nullable |
| active | boolean | |

## demo_bookings

| Column | Type | Notes |
|--------|------|-------|
| id | uuid PK | `booking_id` |
| organization_id | uuid FK | |
| service_id | uuid FK | |
| start_at | timestamptz | |
| end_at | timestamptz | |
| status | text | `confirmed`/`cancelled` |
| customer_ref | text | opaque |
| execution_id | uuid FK | nullable |
| created_at | timestamptz | |

Availability for MVP MAY be computed from business hours + existing bookings (no `demo_slots` table required). Optional later.
