# Persona — Agent Clients / Operators

## Who

Teams that build or operate software agents that perform tasks for end users (consumer assistants, enterprise agents, vertical booking agents).

## Goals

- High task success with low latency and cost
- Stable typed tools rather than brittle DOM
- Clear auth and consent flows
- Deterministic errors and idempotent writes

## Frustrations

- Site UIs change weekly
- CAPTCHA / anti-bot walls
- No standard discovery of business capabilities
- Ambiguous whether a write succeeded

## What they need from AgentReady

- Discovery document / capability registry
- Typed actions with schemas
- Policy signals (ALLOW / DENY / REQUIRES_APPROVAL)
- Versioning and structured errors
- Protocol adapters over time (without locking core)

## Stage 1 status

Hypothesis only — first concrete agent client appears in Stage 13.
