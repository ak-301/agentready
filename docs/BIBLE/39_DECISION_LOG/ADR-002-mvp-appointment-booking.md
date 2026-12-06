# ADR-002 — MVP Domain Is Appointment Booking

- **Status:** Superseded by ADR-006
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Superseded by:** [ADR-006-mvp-wedge-after-evaluation.md](./ADR-006-mvp-wedge-after-evaluation.md)

## Context

Supporting "any website" on day one is too broad. We need one transactional workflow that demonstrates Discover → Understand → Act → Approve → Confirm.

## Decision (historical)

MVP vertical = **appointment booking** (salon/barber/clinic/service business).

Initial actions: `search_services`, `get_service`, `check_availability`, `book_appointment`, `cancel_appointment`.

## Why superseded

This ADR accepted the booking workflow **before** Stage 1 completed a formal alternatives comparison (platform + vertical). ADR-006 re-decides the wedge after documented evaluation. The booking *workflow* outcome is retained; the premature acceptance process is not.

## Alternatives considered (historical)

- E-commerce checkout MVP — deferred (payments/PCI complexity)
- Universal HTML understanding MVP — rejected as core wedge
