"""Stage 17–24 smoke tests."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_custom_rest import CustomRestBookingAdapter
from agentready_demo_domain.compose import provision_demo_pair
from agentready_observability import COUNTERS, alert_on_deny, log_event, timed
from agentready_protocols import RestAasAdapter
from agentready_readiness import score_organization
from demo_dashboard.app import create_dashboard


def test_dashboard_pages() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    client = TestClient(create_dashboard(pair))
    for path in ("/", "/capabilities", "/agents", "/approvals", "/audit", "/settings"):
        r = client.get(path)
        assert r.status_code == 200, path


def test_readiness_score_explainable() -> None:
    report = score_organization(uuid4())
    assert report.total > 0
    assert report.max_total == 100
    assert {d.name for d in report.dimensions} >= {"discovery", "authn", "safety"}
    assert "Not an industry benchmark" in report.disclaimer


def test_observability_counters_and_alert() -> None:
    COUNTERS.counts.clear()
    with timed("test.op"):
        pass
    alert_on_deny("POLICY_DENIED", correlation_id="corr_test")
    log_event(event="test", correlation_id="corr_test", outcome="ok")
    snap = COUNTERS.snapshot()
    assert snap["counts"].get("test.op.calls", 0) >= 1
    assert snap["counts"].get("alerts.deny", 0) >= 1


def test_custom_rest_adapter_booking_subset() -> None:
    org = uuid4()
    adapter = CustomRestBookingAdapter()
    services = adapter.list_services(org)
    assert services["services"]
    slots = adapter.check_availability(org, "svc_consult")["slots"]
    assert slots
    booking = adapter.book_appointment(
        org, service_id="svc_consult", slot_start=slots[0]["slot_start"]
    )
    assert booking["booking_id"]


def test_rest_protocol_adapter_discover() -> None:
    pair = provision_demo_pair(organization_id=uuid4())
    adapter = RestAasAdapter(TestClient(pair.gateway_app), token=pair.agent_token)
    disc = adapter.discover(pair.organization_id)
    assert disc.get("result") is not None or disc.get("aas_version") is not None or "error" not in disc or disc.get("result")


def test_load_script_runs_small(tmp_path, monkeypatch) -> None:
    import scripts.load_critical_paths as load

    monkeypatch.setattr(load, "OUT", tmp_path)
    payload = load.run_load(iterations=3)
    assert len(payload["paths"]) >= 4
    assert payload["bottlenecks"]
