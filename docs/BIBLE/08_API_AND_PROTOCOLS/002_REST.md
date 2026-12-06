# REST Transport (MVP)

## Decision

REST/JSON over HTTPS is the first agent interface (ADR-016).

## Requirements

1. All AAS MVP actions MUST be reachable via REST for the demo agent.
2. REST handlers MUST call shared domain use-cases (not embed policy in controllers).
3. Controllers MUST NOT trust body fields named `policy`, `approved`, or forged `approval` objects.
4. CORS: demo approval UI and agent origins explicitly configured; default deny.

## Non-goals

- GraphQL
- Public unauthenticated EXECUTE
- Defining AAS solely as this REST surface (AAS remains above transports)
