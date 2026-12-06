"""Human website path — independent of AgentReady control plane."""

from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.store import DemoDomainStore
from demo_business_site.app import create_human_site


def test_human_home_and_services() -> None:
    org = uuid4()
    app = create_human_site(organization_id=org)
    client = TestClient(app)
    home = client.get("/")
    assert home.status_code == 200
    assert "Cedar" in home.text
    assert "Book a session" in home.text
    services = client.get("/services")
    assert services.status_code == 200
    assert "Consultation" in services.text
    hz = client.get("/healthz")
    assert hz.status_code == 200
    assert hz.json()["control_plane_required"] is False


def test_human_book_and_cancel() -> None:
    org = uuid4()
    domain = DemoDomainStore()
    app = create_human_site(organization_id=org, domain=domain)
    client = TestClient(app)
    avail = client.get("/api/availability", params={"service_id": "svc_consult"})
    assert avail.status_code == 200
    slot = avail.json()["slots"][0]["slot_start"]
    book = client.post(
        "/book",
        data={
            "service_id": "svc_consult",
            "slot_start": slot,
            "party_name": "Alex Human",
        },
        follow_redirects=False,
    )
    assert book.status_code == 303
    booking_id = book.headers["location"].rsplit("/", 1)[-1]
    conf = client.get(f"/bookings/{booking_id}")
    assert conf.status_code == 200
    assert "You're booked" in conf.text
    assert booking_id in conf.text
    # Slot consumed
    avail2 = client.get("/api/availability", params={"service_id": "svc_consult"})
    assert all(s["slot_start"] != slot for s in avail2.json()["slots"])
    cancel = client.post(f"/bookings/{booking_id}/cancel", follow_redirects=False)
    assert cancel.status_code == 303
    bookings = client.get("/api/bookings").json()["bookings"]
    assert any(b["booking_id"] == booking_id and b["status"] == "cancelled" for b in bookings)
