# ADR-003 — Protocol-Agnostic Core With Adapters

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder

## Context

Agent protocols (including MCP and future standards) will evolve. Building the company around one protocol creates lock-in and existential risk.

## Decision

AgentReady Core (gateway, registry, actions, policy, approval, audit) is protocol-agnostic. MCP/REST/other enter via **adapters**.

```text
Protocol A/B/C → Adapter → AgentReady Core → Business Adapter → Business
```

## Consequences

- Stage 24 implements adapters after core works
- Spec (AAS) is the conceptual contract; protocols map to it
- Engineering avoids leaking protocol-specific types into core domain models

## Alternatives considered

- MCP-native-only company — rejected
- Wait for one winner protocol — rejected (too slow; still need business trust layer)
