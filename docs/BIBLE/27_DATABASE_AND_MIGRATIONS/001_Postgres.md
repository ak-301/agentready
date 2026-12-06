# PostgreSQL

**ADR-015:** PostgreSQL is the system of record.

## MVP settings (guidance)

- UTF8 database
- `timestamptz` for all timestamps
- UUID primary keys (`gen_random_uuid()` via `pgcrypto` or app-side UUIDv4)
- JSONB for flexible payloads with redaction discipline

## Roles (staging/prod target)

| Role | Rights |
|------|--------|
| app | CRUD on transactional tables; INSERT on `audit_events`; no DDL |
| migrator | DDL for migrations |
| readonly | SELECT for debugging |

Exact role SQL in Stage 20.
