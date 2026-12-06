# Demo Business Integration (Stage 12)

Shared **demo domain** system of record for:

1. `apps/demo-business` — independent human website (Cedar & Co.)
2. `DemoBusinessAdapter` — agent path via Action Engine

**Package:** `agentready_demo_domain`  
**ADR:** ADR-024

## Boundary

```text
Human browser ──► demo-business human site ──► DemoDomainStore
Agent          ──► Gateway ──► … ──► DemoBusinessAdapter ──► DemoDomainStore
```

Human site MUST NOT call the Agent Gateway.  
WordPress later = another adapter implementing `BusinessAdapter` against WP SoR.

## Not included

- WordPress plugin (commercial path; not Stage 12 required)
- Payments / high-risk actions
- Durable Postgres (in-memory demo only)
