"""Stage 17 — minimal business dashboard (one tenant, real control-plane data)."""

from __future__ import annotations

from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.testclient import TestClient

from agentready_demo_domain.compose import DemoPair, provision_demo_pair


def create_dashboard(pair: DemoPair) -> FastAPI:
    """Auth-gated-by-fixture dashboard reading in-memory control-plane state."""
    app = FastAPI(title="AgentReady Demo Dashboard", version="0.17.0")
    app.state.pair = pair

    def _shell(title: str, body: str) -> str:
        return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{title}</title>
<style>
body{{font-family:Georgia,serif;margin:0;background:#f6f3ee;color:#1c1917}}
nav{{display:flex;gap:1rem;padding:1rem 1.5rem;background:#1c1917;color:#f6f3ee}}
nav a{{color:#f6f3ee;text-decoration:none}}
main{{padding:1.5rem;max-width:56rem}}
table{{border-collapse:collapse;width:100%}} td,th{{border-bottom:1px solid #d6d3d1;padding:.5rem;text-align:left}}
.note{{color:#57534e;font-size:.9rem}}
</style></head><body>
<nav>
<a href="/">Overview</a>
<a href="/capabilities">Capabilities</a>
<a href="/agents">Agents</a>
<a href="/approvals">Approvals</a>
<a href="/audit">Audit</a>
<a href="/settings">Settings</a>
</nav>
<main>{body}</main>
</body></html>"""

    @app.get("/", response_class=HTMLResponse)
    def overview() -> HTMLResponse:
        p: DemoPair = app.state.pair
        events = len(p.container.audit.events)
        body = f"""
<h1>Overview</h1>
<p class="note">Demo dashboard for one tenant. Not production analytics. No invented metrics.</p>
<ul>
<li>Organization: {p.organization_id}</li>
<li>Agent id: {p.agent_id}</li>
<li>Audit events (in-memory): {events}</li>
</ul>"""
        return HTMLResponse(_shell("Overview", body))

    @app.get("/capabilities", response_class=HTMLResponse)
    def capabilities() -> HTMLResponse:
        p: DemoPair = app.state.pair
        client = TestClient(p.gateway_app)
        r = client.get(
            f"/v1/businesses/{p.organization_id}/capabilities",
            headers={"Authorization": f"Bearer {p.agent_token}", "X-AR-Nonce": "dash-cap-1"},
        )
        rows = ""
        if r.status_code == 200:
            caps = (r.json().get("result") or {})
            # result may be list or dict depending on envelope
            items = caps if isinstance(caps, list) else caps.get("capabilities") or caps.get("items") or []
            if isinstance(caps, dict) and not items:
                items = [caps]
            for c in items if isinstance(items, list) else []:
                name = c.get("name") or c.get("action_name") or c.get("id") or str(c)[:80]
                rows += f"<tr><td>{name}</td></tr>"
        body = f"<h1>Capabilities</h1><table><tr><th>Name</th></tr>{rows or '<tr><td>(see discovery)</td></tr>'}</table>"
        return HTMLResponse(_shell("Capabilities", body))

    @app.get("/agents", response_class=HTMLResponse)
    def agents() -> HTMLResponse:
        p: DemoPair = app.state.pair
        body = f"""<h1>Agents</h1>
<table><tr><th>Agent</th><th>Notes</th></tr>
<tr><td>{p.agent_id}</td><td>Provisioned demo agent (token never shown)</td></tr>
</table>"""
        return HTMLResponse(_shell("Agents", body))

    @app.get("/approvals", response_class=HTMLResponse)
    def approvals() -> HTMLResponse:
        p: DemoPair = app.state.pair
        store = p.container.approval_lifecycle.store
        rows = ""
        # InMemoryApprovalStore — iterate if API allows
        items = getattr(store, "_by_id", None) or getattr(store, "_records", None) or {}
        if isinstance(items, dict):
            for rec in items.values():
                if getattr(rec, "organization_id", None) != p.organization_id:
                    continue
                rows += (
                    f"<tr><td>{rec.approval_id}</td><td>{rec.status.value}</td>"
                    f"<td>{rec.requested_action}</td></tr>"
                )
        body = f"""<h1>Approvals</h1>
<p class="note">Lab/demo store only.</p>
<table><tr><th>ID</th><th>Status</th><th>Action</th></tr>{rows or '<tr><td colspan=3>None yet</td></tr>'}</table>"""
        return HTMLResponse(_shell("Approvals", body))

    @app.get("/audit", response_class=HTMLResponse)
    def audit() -> HTMLResponse:
        p: DemoPair = app.state.pair
        rows = ""
        for e in list(p.container.audit.events)[-50:]:
            rows += f"<tr><td>{getattr(e,'component', '')}</td><td>{getattr(e,'outcome','')}</td><td>{getattr(e,'code','')}</td></tr>"
        body = f"<h1>Audit</h1><table><tr><th>Component</th><th>Outcome</th><th>Code</th></tr>{rows or '<tr><td colspan=3>Empty</td></tr>'}</table>"
        return HTMLResponse(_shell("Audit", body))

    @app.get("/settings", response_class=HTMLResponse)
    def settings() -> HTMLResponse:
        body = """<h1>Settings</h1>
<p class="note">Stub — no production tenant settings. Rate-limit defaults remain gateway Settings.</p>"""
        return HTMLResponse(_shell("Settings", body))

    @app.get("/healthz")
    def healthz() -> dict:
        return {"status": "ok", "service": "demo-dashboard"}

    return app


def provision_dashboard():
    pair = provision_demo_pair()
    return pair, create_dashboard(pair)
