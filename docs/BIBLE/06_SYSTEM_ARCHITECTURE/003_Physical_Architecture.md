# Physical / Deployment Architecture (MVP sketch)

**Status:** Sketch for local + single-host staging. Not production hardening (Stage 20).  
**Bound by:** [009_Non_Negotiable_Principles.md](./009_Non_Negotiable_Principles.md)

## MVP topology

```text
Developer machine / single VM
┌──────────────────────────────────────────────┐
│  docker compose (recommended)                │
│  ┌────────────┐  ┌────────────┐  ┌─────────┐ │
│  │ control    │  │ postgres   │  │ demo    │ │
│  │ plane app  │──│ (tenant    │  │ human   │ │
│  │ (FastAPI   │  │  scoped)   │  │ website │ │
│  │  monolith) │  │            │  │ (static │ │
│  └────────────┘  └────────────┘  │  or     │ │
│                                  │  simple │ │
│                                  │  server)│ │
│                                  └─────────┘ │
└──────────────────────────────────────────────┘
```

Control plane and human website are **separate processes**. Shared compose file does not imply shared failure domain for page serving.

## Fail-safe rule (non-negotiable)

1. The human website process/container MUST NOT require the AgentReady control plane (API/gateway) to be healthy in order to serve the human-facing site.
2. Failure or unavailability of AgentReady MUST NOT unnecessarily take down the human website.
3. Agent paths are additive. Any human booking/contact UX on the demo site is independent of the agent gateway (it may use its own backend; it MUST NOT hard-depend on AgentReady for HTML delivery).

## What we explicitly defer

- Kubernetes, service mesh, multi-region
- Separate microservices network (module seams allow later split without domain rewrite)
- CDN/WAF design (note as future)
- Redis — optional later for rate-limit/idempotency cache if measured need

## Environments (logical)

| Env | Purpose |
|-----|---------|
| local | Dev + tests |
| staging | Integration / demos |
| production | After Stage 20 |

## Secrets

`.env` locally; never commit secrets. Secret manager in Stage 20.
