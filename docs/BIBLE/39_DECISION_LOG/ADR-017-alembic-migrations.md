# ADR-017 — Alembic for Schema Migrations

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-014, ADR-015

## Context

PostgreSQL schema must evolve with approvals, audit, and demo booking tables. Ad-hoc SQL in production is unsafe.

## Decision

Use **Alembic** (with SQLAlchemy) for migrations in the FastAPI modular monolith repo.

## Consequences

- Migration files reviewed in PRs
- CI SHOULD apply migrations on staging deploy (Stage 20)
- First migration created when Stage 6 (or bootstrap) introduces the app skeleton

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Raw SQL only, no tool | Weak history/order guarantees |
| Prisma/another ecosystem | Stack mismatch with FastAPI/Python |

## Revisit if

Monorepo later splits data layer into a separate service with a different toolchain.
