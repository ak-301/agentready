# ADR-024 — Demo Dual-Interface Integration via Shared Domain Store

- **Status:** Accepted
- **Date:** 2026-08-09
- **Deciders:** Founder
- **Related:** ADR-001, ADR-007, ADR-014, Stage 12

## Context

Stage 12 must prove AgentReady can make an existing website agent-accessible **without** redesigning the human site, and without shipping WordPress yet. Human and agent interfaces must both be real; AgentReady failure must not unnecessarily break humans.

## Decision

1. Ship **Cedar & Co.** controlled demo human site (`apps/demo-business`) as a **separate** FastAPI/HTML app.
2. Extract **`DemoDomainStore`** (`integrations/demo-business` / `agentready_demo_domain`) as the demo business SoR.
3. Keep **`DemoBusinessAdapter`** as the Action Engine boundary into that SoR.
4. Human site calls the domain API **directly** — never the Agent Gateway.
5. Dual-interface demos may share one store instance; processes remain logically independent.
6. **Do not** implement WordPress plugin in Stage 12.
7. Do not register agent `cancel_appointment` yet; human cancel only.

## Consequences

- Clear proof of additive dual interface
- WordPress can later implement the same `BusinessAdapter` pattern
- In-memory only; not production-ready

## Alternatives rejected

| Alternative | Why rejected |
|-------------|--------------|
| Mount human pages on gateway | Couples human uptime to control plane |
| WordPress plugin in Stage 12 | Violates demo-first sequencing (ADR-007) |
| Agent-only demo without human site | Fails original vision validation |

## Revisit if

WordPress adapter implementation begins — preserve protocol; replace SoR backend only.
