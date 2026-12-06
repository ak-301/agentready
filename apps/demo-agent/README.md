# Demo Agent (Stage 13)

Deterministic **HTTP tool client** that exercises the AgentReady control path for the first AAS demonstration workflow (appointment booking).

This is **not** a production agent product, an LLM chat app, or a booking product. It proves one agent client can run:

`discover → list_services → check_availability → prepare_booking → (human approve) → book_appointment → confirmation`

## Principles

- Talks only to the AgentReady Gateway (additive agent layer)
- Does **not** modify or replace the human website
- Does **not** self-approve bookings (approval is an external hook / lifecycle call)
- Records step timings locally; does **not** invent a browser baseline

## Library usage (tests)

```python
from demo_agent import GatewayAgentClient, run_booking_flow

client = GatewayAgentClient(http=test_client, organization_id=org, token=token)
result = run_booking_flow(
    client,
    service_id="svc_consult",
    approve=lambda approval_id: lifecycle.approve(...),
)
assert result.booking_id
```

## CLI

```bash
# Against a live gateway (token + org required)
demo-agent --base-url http://127.0.0.1:8000 \
  --org-id 00000000-0000-4000-8000-000000000012 \
  --token "$AGENT_TOKEN"
```

Without an approver hook, the CLI stops after `prepare_booking` and prints the `approval_id` (human approval remains first-class).

## Metrics

Each run emits step wall-clock timings. Browser baseline comparison is out of scope until Stage 15 evaluation harness exists.
