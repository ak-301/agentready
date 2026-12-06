# ADR-018 — Gateway Pipeline with Fail-Closed Boundary Defaults

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-012, ADR-014, ADR-016, Stage 6

## Context

Stage 6 must ship an Agent Gateway skeleton without implementing AuthN, AuthZ, Policy, Approval, or Execution runtimes. Soft “allow all” stubs would look production-ready and violate untrusted-agent / fail-closed principles.

## Decision

1. Implement the gateway as a FastAPI modular-monolith package `agentready_gateway` under `services/gateway/`.
2. Express AuthN, AuthZ, Policy, Approval, Execution, Audit, and RateLimit as **separate protocols**.
3. Default production wiring uses **fail-closed** implementations returning `COMPONENT_NOT_IMPLEMENTED` (HTTP 501) — never silent allow.
4. REST routes are a transport binding only; AAS remains the semantic layer.
5. Static MVP action catalog lives in gateway code for resolution until Capability Registry (Stage 7); catalog is capability/action generic (demo booking action names are conformance labels only).
6. `apps/demo-salon` renamed to `apps/demo-business` for terminology hygiene.

## Consequences

- Default agent calls fail closed until later stages inject real boundaries.
- Tests may wire explicit test doubles; those doubles are not default runtime behavior.
- Clear seams for Stages 7–12 without rewriting the pipeline shape.

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Allow-all stubs “for demo” | Appears secure; violates ADR-012 |
| Defer all code until AuthN exists | Blocks pipeline/contract learning |
| Booking-centric gateway types | Violates control-platform identity |

## Revisit if

Capability Registry needs to own catalog exclusively (Stage 7) — move static catalog behind a registry interface without changing pipeline order.
