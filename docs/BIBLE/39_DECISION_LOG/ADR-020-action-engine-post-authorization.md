# ADR-020 — Action Engine Executes Only After Upstream Authorization

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-012, ADR-018, ADR-019, Stage 8, AAS v0.1

## Context

Stage 8 needs action execution (read → prepare → execute demo workflow) without collapsing Policy/Approval into the executor.

## Decision

1. Implement `agentready_action_engine` as a modular-monolith package.
2. Action Engine accepts `AuthorizedExecutionRequest` with explicit upstream completion flags and MUST fail closed if incomplete.
3. Engine MUST NOT authorize, grant permissions, or evaluate policy.
4. Pipeline order remains: AuthN → AuthZ → Policy → Approval(when required) → Action Engine → Adapter → Audit.
5. Use a generic `BusinessAdapter`; Stage 8 ships `DemoBusinessAdapter` for the AAS demo booking workflow (not salon-hardcoded engine logic).
6. Level 4 EXECUTE requires idempotency keys; in-memory store for Stage 8.
7. `DemoApprovalGate` may bind prepare→execute for demos; full Approval Service remains Stage 11.
8. `prepare_booking` does not require prior approval; `book_appointment` does.

## Consequences

- Clear seams for Stages 9–12
- Tests can prove read/prepare/book only when upstream doubles + approval gate are wired
- Default production still fails closed at AuthN

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Soft-allow execution without auth context | Violates untrusted-agent / fail-closed |
| Policy inside Action Engine | Second policy engine |
| Salon-specific engine core | Violates genericity |

## Revisit if

Durable execution/idempotency tables land with migrations; keep the same request contract.
