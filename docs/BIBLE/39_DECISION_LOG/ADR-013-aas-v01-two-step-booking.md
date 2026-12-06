# ADR-013 — AAS v0.1 Action Naming and Two-Step Booking

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-007, ADR-012, Volume 03 MVP, AAS `004_Actions.md`

## Context

Stage 2 left open whether booking is one action with policy or an explicit prepare/execute pair.

## Decision

MVP AAS uses a **two-step booking protocol**:

1. `prepare_booking` (Level 3) — creates approval material; MUST NOT finalize booking  
2. `book_appointment` (Level 4) — EXECUTE with valid approval binding  

Also normative: `list_services`/`search_services`, `get_service`, `check_availability`.

## Consequences

- Gateway/OpenAPI in later stages MUST expose these names (or versioned equivalents)
- Acceptance criteria map prepare → approve → book
- Single-call “book with embedded approval already done” MAY be added later as sugar but MUST preserve approval binding semantics

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Single `book_appointment` that both prepares and executes | Harder to reason about approval object lifecycle in demos/tests |
| Agent-side-only approval flag | Violates ADR-012 |

## Revisit if

UX research shows two steps too heavy *and* a single endpoint can still meet digest-bound approval guarantees.
