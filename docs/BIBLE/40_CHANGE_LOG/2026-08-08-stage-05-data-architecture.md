# 2026-08-08 — Stage 05 Data Architecture

- **Stage:** 5
- **Date:** 2026-08-08
- **Reason:** Define minimal Postgres schema for MVP control plane + demo booking

## Changes

- Volume 07: overview, ERD, entities, constraints/indexes, retention
- Volume 27: Postgres, Alembic plan, backup stub
- ADR-017 Alembic

## Architecture impact

Concrete tables for orgs, agents, permissions, approvals, executions, audit, idempotency, demo services/bookings

## Security impact

Tenant `organization_id` on all scoped tables; token hashes only; append-only audit intent

## Migration required

First Alembic migration when app skeleton lands (Stage 6+)
