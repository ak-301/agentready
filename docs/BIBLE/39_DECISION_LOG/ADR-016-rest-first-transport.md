# ADR-016 — REST First; Protocol Adapters Later

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder
- **Related:** ADR-003

## Context

Agents need a concrete MVP transport. MCP and others matter long-term but must not define the core.

## Decision

1. **REST/JSON** is the first agent transport for demo + tests.
2. Domain use-cases sit behind the gateway independent of protocol.
3. MCP (or others) arrive as **adapters** in Stage 24+.
4. **AAS** (Volume 05) remains the conceptual/specification layer **above** REST and any future transport. REST is a binding, not the definition of the entire AgentReady protocol.

## Consequences

- OpenAPI becomes the practical MVP wire contract for the REST binding
- AAS remains the semantic/normative contract
- No MCP dependency for Stage 13 demo
- Adding transports MUST NOT redefine AuthN/AuthZ/policy/approval/execution/audit semantics

## Alternatives rejected

| Alternative | Why rejected |
|-------------|----------------------|
| MCP-only MVP | Protocol lock-in; slower demo agent diversity |
| Dual REST+MCP day one | Extra scope before core proof |
| Treating REST as AAS itself | Collapses specification and transport; blocks adapters |

## Revisit if

A launch partner requires MCP immediately *after* core use-cases exist — add adapter without redesigning domain or AAS.
