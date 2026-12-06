# Demo Business Site — Cedar & Co.

**Package:** `demo_business_site`  
**Path:** `apps/demo-business/`

## What it is

A normal human website for a fictional consulting practice that offers appointment booking. It is **not** an AgentReady UI and **not** an AI-only interface.

## Routes

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/` | Brand hero |
| GET | `/services` | Human service list |
| GET/POST | `/book` | Human booking |
| GET | `/bookings/{id}` | Confirmation |
| POST | `/bookings/{id}/cancel` | Human cancel |
| GET | `/healthz` | Human-site liveness |
| GET | `/api/*` | Test helpers |

## Independence

- Does not import or call `agentready_gateway` request paths
- Optional shared `DemoDomainStore` for dual-interface demos only
