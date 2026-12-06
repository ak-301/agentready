# ADR-015 — PostgreSQL as Primary Store

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder

## Context

MVP needs durable storage for tenants, grants, approvals, bookings, idempotency keys, and audit events with transactional integrity (approval → execute).

## Decision

Use **PostgreSQL** as the system of record for MVP.

Redis MAY be added later for caching/rate limits if measured need exists — not required to start.

## Consequences

- Migrations via standard tool (Alembic likely; finalize Stage 5/27)
- Audit and idempotency tables in same transactional boundary where needed

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| SQLite only | Weak for staging/concurrency story |
| Document DB as primary | Weaker relational constraints for approvals/idempotency |
| Dynamo-style serverless DB | Premature lock-in for MVP |

## Revisit if

Extreme scale or multi-region requirements appear post-product-market fit.
