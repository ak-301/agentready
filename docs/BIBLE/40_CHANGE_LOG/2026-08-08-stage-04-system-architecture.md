# 2026-08-08 — Stage 04 System Architecture

- **Stage:** 4
- **Date:** 2026-08-08
- **Reason:** Design control-plane architecture and lock MVP stack choices before data modeling and coding

## Changes

- Volume 06: C4 overview, logical/physical architecture, components, flows, sequences, trust boundaries
- Volume 08: REST-first API overview and adapter stance
- ADR-014 Modular monolith + FastAPI
- ADR-015 PostgreSQL
- ADR-016 REST first

## Architecture impact

Defines modular monolith control plane; human site independent; REST gateway; Postgres

## Security impact

Trust boundaries documented; aligns with ADR-012

## Migration required

No code yet

## Performance note

Correctness-first; no invented latency SLOs; Redis deferred until measured need
