# Adapter Pattern (Stage 12)

**ADR:** ADR-024

## Role

`BusinessAdapter` is the only Action Engine ↔ business system boundary for side effects.

```text
Agent → AuthN → AuthZ → Policy → Approval → Action Engine → BusinessAdapter → Business SoR → Audit
```

Adapters:

- MUST NOT authorize, evaluate policy, or mint approvals
- MUST map generic action names to backend operations
- MAY share a domain store with a human site for demos
- SHOULD be swappable (demo domain today; WordPress SoR later)

## Stage 12 implementation

| Piece | Location |
|-------|----------|
| Protocol | `agentready_action_engine.adapters.protocol.BusinessAdapter` |
| Demo adapter | `agentready_action_engine.adapters.demo_business.DemoBusinessAdapter` |
| Shared SoR | `agentready_demo_domain.store.DemoDomainStore` |
| Human site | `demo_business_site` (direct domain API, not adapter) |
