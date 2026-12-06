# Migrations

## Decision

Use **Alembic** with SQLAlchemy models (or SQLAlchemy metadata) co-located with the FastAPI modular monolith (ADR-014, ADR-017).

## Rules

1. All schema changes MUST go through migrations — no manual prod DDL.
2. Migrations MUST be expandable/reviewable in PRs.
3. Prefer additive migrations; destructive changes require explicit approval + backup.
4. Seed data for demo org/services/agent SHOULD be a separate seed script/command, not buried silently in DDL (except tiny reference rows if needed).
5. Local: `alembic upgrade head` via compose/bootstrap script (Stage 6+).

## Initial migration contents (planned)

Create tables listed in Volume 07 `003_Entities.md` + indexes/constraints from `004_Constraints.md`.

## Non-goals now

- Implementing migration files in this stage (docs only) — first migration lands with Stage 6 bootstrap unless pulled earlier.
