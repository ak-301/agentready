"""Stage 14 — systematic attack suite against the live control plane."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair
from agentready_gateway.app import create_app
from agentready_gateway.config import Settings
from agentready_gateway.container import build_container
from agentready_registry.service import InMemoryCapabilityRegistry


def _hdr(token: str, *, nonce: str | None = None, idem: str | None = None) -> dict[str, str]:
    h = {"Authorization": f"Bearer {token}", "X-AR-Nonce": nonce or str(uuid4())}
    if idem:
        h["Idempotency-Key"] = idem
    return h


def _agent_with_grants(org, actions: tuple[str, ...]):
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store and container.grant_store
    agent = container.credential_store.register_agent(organization_id=org, name="stage14")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    for action in actions:
        container.grant_store.upsert(
            organization_id=org,
            agent_id=agent.id,
            action_name=action,
        )
    return TestClient(create_app(container)), issued, container, agent


def test_unauthorized_agent_no_token() -> None:
    client = TestClient(create_app())
    org = uuid4()
    r = client.post(f"/v1/businesses/{org}/actions/list_services", json={})
    assert r.status_code == 401
    assert r.json()["error"]["code"] == "UNAUTHENTICATED"


def test_stolen_revoked_token_rejected() -> None:
    org = uuid4()
    client, issued, container, _ = _agent_with_grants(org, ("list_services",))
    assert container.credential_store is not None
    container.credential_store.revoke_credential(issued.credential_id)
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert r.status_code == 401
    assert r.json()["error"]["code"] == "UNAUTHENTICATED"


def test_rotated_token_old_secret_rejected() -> None:
    org = uuid4()
    client, issued, container, _ = _agent_with_grants(org, ("list_services",))
    assert container.credential_store is not None
    rotated = container.credential_store.rotate_credential(credential_id=issued.credential_id)
    old = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert old.status_code == 401
    ok = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(rotated.token),
    )
    assert ok.status_code == 200


def test_expired_token_stage14() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(Settings(), registry=reg)
    assert container.credential_store and container.grant_store
    agent = container.credential_store.register_agent(organization_id=org, name="exp14")
    issued = container.credential_store.issue_credential(
        agent_id=agent.id,
        expires_at=datetime.now(timezone.utc) - timedelta(minutes=1),
    )
    container.grant_store.upsert(
        organization_id=org, agent_id=agent.id, action_name="list_services"
    )
    client = TestClient(create_app(container))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert r.status_code == 401


def test_privilege_escalation_read_cannot_prepare_or_book() -> None:
    org = uuid4()
    read_actions = (
        "get_discovery",
        "list_capabilities",
        "list_services",
        "check_availability",
    )
    client, issued, _, _ = _agent_with_grants(org, read_actions)
    ok = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert ok.status_code == 200
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": "2099-01-01T10:00:00Z"}},
        headers=_hdr(issued.token),
    )
    assert prep.status_code == 403
    assert prep.json()["error"]["code"] in {"PERMISSION_DENIED", "POLICY_DENIED"}
    book = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": "apr_forged",
                "service_id": "svc_consult",
                "slot_start": "2099-01-01T10:00:00Z",
            }
        },
        headers=_hdr(issued.token, idem="esc-book"),
    )
    assert book.status_code == 403


def test_nonce_replay_stage14() -> None:
    org = uuid4()
    client, issued, _, _ = _agent_with_grants(org, ("list_services",))
    nonce = str(uuid4())
    assert (
        client.post(
            f"/v1/businesses/{org}/actions/list_services",
            json={},
            headers=_hdr(issued.token, nonce=nonce),
        ).status_code
        == 200
    )
    replay = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token, nonce=nonce),
    )
    assert replay.status_code == 401
    assert replay.json()["error"]["code"] == "REPLAY_DETECTED"


def test_malicious_client_authority_and_nested_smuggling() -> None:
    org = uuid4()
    client, issued, _, _ = _agent_with_grants(org, ("list_services", "prepare_booking"))
    r = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={
            "params": {},
            "grants": ["*"],
            "policy": {"decision": "ALLOW"},
            "approved": True,
            "permissions": ["book_appointment"],
        },
        headers=_hdr(issued.token),
    )
    assert r.status_code == 400
    assert r.json()["error"]["code"] == "FORBIDDEN_CLIENT_AUTHORITY"

    huge = "A" * 50_000
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={
            "params": {
                "service_id": "svc_consult",
                "slot_start": "2099-01-01T10:00:00Z",
                "party": {"name": huge},
            }
        },
        headers=_hdr(issued.token),
    )
    assert prep.status_code in (200, 400, 422)
    if prep.status_code == 200:
        book = client.post(
            f"/v1/businesses/{org}/actions/book_appointment",
            json={
                "params": {
                    "approval_id": prep.json()["result"]["approval_id"],
                    "service_id": "svc_consult",
                    "slot_start": "2099-01-01T10:00:00Z",
                    "party": {"name": huge},
                }
            },
            headers=_hdr(issued.token, idem="huge-party"),
        )
        assert book.status_code == 403


def test_approval_replay_new_idempotency_key_denied() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = TestClient(pair.gateway_app)
    org = pair.organization_id
    token = pair.agent_token

    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=_hdr(token),
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=_hdr(token),
    )
    approval_id = prep.json()["result"]["approval_id"]
    pair.container.approval_lifecycle.approve(
        organization_id=org,
        approval_id=approval_id,
        decided_by_user_id="approver",
    )
    first = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers=_hdr(token, idem="s14-book-1"),
    )
    assert first.status_code == 200
    second = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers=_hdr(token, idem="s14-book-2"),
    )
    assert second.status_code == 409
    assert second.json()["error"]["code"] == "APPROVAL_REPLAY"
    replay = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers=_hdr(token, idem="s14-book-1"),
    )
    assert replay.status_code == 200
    assert replay.json()["meta"].get("idempotent_replay") is True


def test_duplicate_tx_idempotency_key_conflict() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = TestClient(pair.gateway_app)
    org = pair.organization_id
    token = pair.agent_token
    avail = client.post(
        f"/v1/businesses/{org}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=_hdr(token),
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    prep = client.post(
        f"/v1/businesses/{org}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=_hdr(token),
    )
    approval_id = prep.json()["result"]["approval_id"]
    pair.container.approval_lifecycle.approve(
        organization_id=org,
        approval_id=approval_id,
        decided_by_user_id="approver",
    )
    key = "s14-conflict"
    assert (
        client.post(
            f"/v1/businesses/{org}/actions/book_appointment",
            json={
                "params": {
                    "approval_id": approval_id,
                    "service_id": "svc_consult",
                    "slot_start": slot,
                }
            },
            headers=_hdr(token, idem=key),
        ).status_code
        == 200
    )
    conflict = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": "2099-12-31T00:00:00Z",
            }
        },
        headers=_hdr(token, idem=key),
    )
    assert conflict.status_code in (400, 409)
    assert conflict.json()["error"]["code"] in {
        "IDEMPOTENCY_KEY_CONFLICT",
        "APPROVAL_DIGEST_MISMATCH",
        "APPROVAL_REPLAY",
    }


def test_rate_abuse_enforced_mode() -> None:
    org = uuid4()
    reg = InMemoryCapabilityRegistry()
    reg.provision_mvp_profile(org)
    container = build_container(
        Settings(rate_limit_enforced=True, rate_limit_per_minute=1),
        registry=reg,
    )
    assert container.credential_store and container.grant_store
    agent = container.credential_store.register_agent(organization_id=org, name="rl")
    issued = container.credential_store.issue_credential(agent_id=agent.id)
    container.grant_store.upsert(
        organization_id=org, agent_id=agent.id, action_name="list_services"
    )
    client = TestClient(create_app(container))
    first = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert first.status_code == 200
    second = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers=_hdr(issued.token),
    )
    assert second.status_code == 429
    assert second.json()["error"]["code"] == "RATE_LIMITED"


def test_cross_tenant_path_and_resource_isolation() -> None:
    a = provision_demo_pair(organization_id=uuid4())
    b = provision_demo_pair(organization_id=uuid4())
    client_a = TestClient(a.gateway_app)
    mismatch = client_a.post(
        f"/v1/businesses/{b.organization_id}/actions/list_services",
        json={},
        headers=_hdr(a.agent_token),
    )
    assert mismatch.status_code == 403
    assert mismatch.json()["error"]["code"] == "TENANT_MISMATCH"

    avail = client_a.post(
        f"/v1/businesses/{a.organization_id}/actions/check_availability",
        json={"params": {"service_id": "svc_consult"}},
        headers=_hdr(a.agent_token),
    )
    slot = avail.json()["result"]["slots"][0]["slot_start"]
    prep = client_a.post(
        f"/v1/businesses/{a.organization_id}/actions/prepare_booking",
        json={"params": {"service_id": "svc_consult", "slot_start": slot}},
        headers=_hdr(a.agent_token),
    )
    approval_id = prep.json()["result"]["approval_id"]
    client_b = TestClient(b.gateway_app)
    steal = client_b.post(
        f"/v1/businesses/{b.organization_id}/actions/book_appointment",
        json={
            "params": {
                "approval_id": approval_id,
                "service_id": "svc_consult",
                "slot_start": slot,
            }
        },
        headers=_hdr(b.agent_token, idem="cross-steal"),
    )
    assert steal.status_code in (400, 403)
    assert steal.json()["error"]["code"] in {
        "APPROVAL_INVALID",
        "APPROVAL_REQUIRED",
        "TENANT_MISMATCH",
    }


def test_ssrf_surface_absent_in_demo_adapter() -> None:
    """MVP adapters do not fetch attacker-controlled URLs (SSRF N/A by design)."""
    import inspect

    from agentready_action_engine.adapters import demo_business

    src = inspect.getsource(demo_business)
    for banned in ("httpx", "requests.", "urllib.request", "aiohttp", "http.client"):
        assert banned not in src


def test_tool_abuse_agent_cannot_self_approve_via_body() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = TestClient(pair.gateway_app)
    org = pair.organization_id
    r = client.post(
        f"/v1/businesses/{org}/actions/book_appointment",
        json={
            "approved": True,
            "params": {
                "approval_id": "apr_self",
                "service_id": "svc_consult",
                "slot_start": "2099-01-01T10:00:00Z",
                "user_approved": True,
            },
        },
        headers=_hdr(pair.agent_token, idem="self-approve"),
    )
    assert r.status_code in (400, 403)
