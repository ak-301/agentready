# Protocol Adapters

## Principle (ADR-003)

```text
External protocol (e.g. MCP) → Adapter → AgentReady domain use-cases → Adapter response
```

## MVP

No MCP adapter required.

## Later (Stage 24)

Adapters MUST preserve:

- AuthN/AuthZ/policy semantics
- Approval binding
- Idempotency
- Audit

Adapters MUST NOT introduce a bypass path around policy.
