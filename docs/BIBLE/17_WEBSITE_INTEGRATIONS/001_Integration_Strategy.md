# Integration Strategy (Stage 12)

**ADR:** ADR-024, ADR-001, ADR-007

## Decision for Stage 12

**Controlled demo human site first** (`apps/demo-business` — Cedar & Co.), not WordPress plugin.

WordPress remains the **commercial target** after demo proof (ADR-007). Stage 12 establishes the adapter/domain boundary so WP can plug in later without rewriting AgentReady core.

## Dual interface

| Interface | Surface | Depends on Gateway? |
|-----------|---------|---------------------|
| Human | HTML site (`demo_business_site`) | **No** |
| Agent | AAS REST via Agent Gateway | Yes |

Shared optional SoR: `DemoDomainStore` (`agentready_demo_domain`).

```text
Human browser ──► Human site ──────────────► DemoDomainStore
Agent         ──► Gateway → … → Adapter ──► DemoDomainStore
```

## Rules

1. Additive agent layer only (ADR-001)
2. Human site process ≠ control-plane process
3. Human `/healthz` must not require gateway health
4. Core packages stay capability/action generic (no salon-hardcoded product core)
5. Appointment booking = first AAS demonstration workflow only
