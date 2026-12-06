# 002 Tool Use

**Status:** Active (Stage 13)

## Tool surface (Stage 13)

| Tool | Gateway call | Purpose |
|------|--------------|---------|
| `discover` | `GET /v1/businesses/{id}/discovery` | AAS discovery document |
| `list_capabilities` | `GET .../capabilities` | Capability list |
| `list_services` | `POST .../actions/list_services` | Demo services |
| `check_availability` | `POST .../actions/check_availability` | Slots for a service |
| `prepare_booking` | `POST .../actions/prepare_booking` | Creates PENDING approval |
| `book_appointment` | `POST .../actions/book_appointment` | Execute after approve (+ Idempotency-Key) |

Implementation: `demo_agent.tools` → `GatewayAgentClient`.

## Rules

1. One fresh `X-AR-Nonce` per request.
2. Never send authority fields (`policy`, `approved`, `grants`, `agent_id`, …).
3. Binding parameters for book must match prepare digest (`service_id`, `slot_start`, `party`).
4. Approval is **not** a tool the agent owns; it is an external human decision.

## Non-tools (out of scope Stage 13)

- MCP adapters
- LLM function-calling providers
- Browser automation of the human site
- Payment / high-risk actions
