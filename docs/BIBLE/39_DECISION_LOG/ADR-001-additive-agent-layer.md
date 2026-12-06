# ADR-001 — Additive Agent Layer (Never Replace Human Website)

- **Status:** Accepted
- **Date:** 2026-08-08
- **Deciders:** Founder

## Context

AI-agent access to websites is often imagined as redesigning sites for machines, which risks destroying brand, SEO, and human UX — a deal-breaker for adoption.

## Decision

AgentReady is an **additive parallel interface**. The human website remains the human experience. Agents use a structured, permissioned layer.

## Consequences

- Product and engineering must verify zero meaningful UI/SEO/perf regressions (Stage 16)
- Plugin/SDK must not inject visible UI changes by default
- Fallback: human site works if AgentReady is down
- Marketing must emphasize "Website + Agent Layer," not "AI Website"

## Alternatives considered

- Rebuild sites as agent-first UIs — rejected (adoption suicide)
- Pure browser automation product — rejected as core (fragile, hard to govern)
