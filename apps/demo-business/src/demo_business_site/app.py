"""Cedar & Co. — independent human-facing demo website.

Does NOT depend on the AgentReady control plane.
Shares optional DemoDomainStore with the agent adapter for dual-interface demos.
"""

from __future__ import annotations

from pathlib import Path
from uuid import UUID

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from agentready_demo_domain.errors import DomainError
from agentready_demo_domain.store import DemoDomainStore

from demo_business_site import __version__
from demo_business_site.pages import book_page, home_page, services_page, success_page

STATIC_DIR = Path(__file__).resolve().parent / "static"


def create_human_site(
    *,
    organization_id: UUID | None = None,
    domain: DemoDomainStore | None = None,
    business_name: str = "Cedar & Co.",
) -> FastAPI:
    """
    Factory for the human website process.

    Intentionally separate from agentready_gateway.create_app.
    Never calls the Agent Gateway. AgentReady downtime must not break this app.
    """

    org = organization_id or UUID("00000000-0000-4000-8000-000000000012")
    store = domain or DemoDomainStore(business_name=business_name)
    store.ensure_seeded(org)

    app = FastAPI(
        title=f"{business_name} (human site)",
        version=__version__,
        description="Independent human website — not the AgentReady control plane.",
    )
    app.state.organization_id = org
    app.state.domain = store
    app.state.business_name = business_name
    app.state.control_plane_required = False

    if STATIC_DIR.is_dir():
        app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    @app.get("/healthz")
    def healthz() -> dict[str, object]:
        """Human-site liveness — independent of gateway /healthz."""
        return {
            "status": "ok",
            "service": "demo-business-human-site",
            "version": __version__,
            "control_plane_required": False,
            "organization_id": str(org),
        }

    @app.get("/", response_class=HTMLResponse)
    def home(request: Request) -> HTMLResponse:
        return HTMLResponse(home_page(business_name=business_name))

    @app.get("/services", response_class=HTMLResponse)
    def services(request: Request) -> HTMLResponse:
        items = store.list_services(org)
        return HTMLResponse(services_page(business_name=business_name, services=items))

    @app.get("/book", response_class=HTMLResponse)
    def book_form(request: Request, service_id: str = "svc_consult") -> HTMLResponse:
        try:
            slots = store.check_availability(org, service_id)
            svc = store.get_service(org, service_id)
        except DomainError as exc:
            return HTMLResponse(
                services_page(
                    business_name=business_name,
                    services=store.list_services(org),
                    error=exc.message,
                ),
                status_code=exc.http_status,
            )
        return HTMLResponse(
            book_page(
                business_name=business_name,
                service=svc,
                slots=slots,
            )
        )

    @app.post("/book")
    def book_submit(
        service_id: str = Form(...),
        slot_start: str = Form(...),
        party_name: str = Form(...),
    ):
        try:
            booking = store.book_direct(
                org,
                service_id=service_id,
                slot_start=slot_start,
                party_name=party_name.strip() or "Guest",
                source="human_website",
            )
        except DomainError as exc:
            return HTMLResponse(
                book_page(
                    business_name=business_name,
                    service=store.get_service(org, service_id)
                    if service_id in {s["service_id"] for s in store.list_services(org)}
                    else {"service_id": service_id, "name": service_id},
                    slots=store.check_availability(org, service_id)
                    if service_id
                    else [],
                    error=exc.message,
                ),
                status_code=exc.http_status,
            )
        return RedirectResponse(url=f"/bookings/{booking['booking_id']}", status_code=303)

    @app.get("/bookings/{booking_id}", response_class=HTMLResponse)
    def booking_success(booking_id: str) -> HTMLResponse:
        try:
            booking = store.get_booking(org, booking_id)
        except DomainError as exc:
            return HTMLResponse(
                home_page(business_name=business_name, error=exc.message),
                status_code=exc.http_status,
            )
        return HTMLResponse(success_page(business_name=business_name, booking=booking))

    @app.post("/bookings/{booking_id}/cancel")
    def cancel_booking(booking_id: str):
        try:
            store.cancel_booking(org, booking_id)
        except DomainError as exc:
            return JSONResponse(
                {"error": {"code": exc.code, "message": exc.message}},
                status_code=exc.http_status,
            )
        return RedirectResponse(url="/services", status_code=303)

    # JSON helpers for tests / dual-interface checks (still human-site process)
    @app.get("/api/services")
    def api_services() -> dict:
        return {"services": store.list_services(org)}

    @app.get("/api/availability")
    def api_availability(service_id: str = "svc_consult") -> dict:
        try:
            return {"slots": store.check_availability(org, service_id)}
        except DomainError as exc:
            return JSONResponse(
                {"error": {"code": exc.code, "message": exc.message}},
                status_code=exc.http_status,
            )

    @app.get("/api/bookings")
    def api_bookings() -> dict:
        return {"bookings": store.list_bookings(org)}

    return app
