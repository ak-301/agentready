# Demo Business Human Site (Stage 12)

**Cedar & Co.** — controlled demo human website for appointment booking.

## Principles

- Independent process from AgentReady Gateway
- Human UX is not an AI-only interface
- `/healthz` here does not require control-plane health
- Optional shared `DemoDomainStore` with the agent adapter for dual-interface demos

## Run

```bash
# from repo root with venv
PYTHONPATH=apps/demo-business/src:integrations/demo-business/src \
  python -m demo_business_site
# → http://127.0.0.1:8080
```

Gateway (separate terminal):

```bash
agentready-gateway
```

## Not a booking product

This site demonstrates that an existing human website can keep working while AgentReady adds an agent-accessible control layer.
