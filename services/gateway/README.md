# Agent Gateway (Stage 6)

REST transport binding for AAS. This is the control-plane entrypoint for untrusted agents.

## Run locally

```bash
cd /path/to/AgentReady
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn agentready_gateway.app:create_app --factory --port 8080
```

## Health

`GET /healthz` — control-plane liveness only. Human websites must not depend on it.

## Agent API (fail-closed by default)

- `GET /v1/businesses/{business_id}/discovery`
- `POST /v1/businesses/{business_id}/actions/{action_name}`

Default AuthN/AuthZ/Policy/Approval/Execution boundaries return `COMPONENT_NOT_IMPLEMENTED` (HTTP 501).

## Not in Stage 6

Authentication runtime, policy engine, approval service, action execution, WordPress, demo-business site, booking product logic.
