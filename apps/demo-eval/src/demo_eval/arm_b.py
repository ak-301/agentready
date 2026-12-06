"""Arm B — deterministic scripted baseline against demo-business (black box)."""

from __future__ import annotations

from time import perf_counter
from typing import Any
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.store import DemoDomainStore
from demo_business_site.app import create_human_site
from demo_eval.schema import TrialResult


def run_browser_baseline_trial(
    *,
    service_id: str = "svc_consult",
    party_name: str = "Baseline Guest",
) -> TrialResult:
    """
    Scripted HTTP interactions against the human site only.

    Uses human-site routes (/ , /services, /book, /api/availability).
    Does not call the AgentReady Gateway.
    """
    org = uuid4()
    store = DemoDomainStore()
    store.ensure_seeded(org)
    app = create_human_site(organization_id=org, domain=store)
    http = TestClient(app)

    steps: list[dict[str, Any]] = []
    t0 = perf_counter()

    def step(name: str, fn) -> Any:
        s0 = perf_counter()
        try:
            out = fn()
            steps.append(
                {
                    "step": name,
                    "duration_ms": round((perf_counter() - s0) * 1000, 3),
                    "ok": True,
                }
            )
            return out
        except Exception as exc:  # noqa: BLE001 — record as measured failure
            steps.append(
                {
                    "step": name,
                    "duration_ms": round((perf_counter() - s0) * 1000, 3),
                    "ok": False,
                    "detail": type(exc).__name__,
                }
            )
            raise

    try:
        step("get_home", lambda: _require_ok(http.get("/")))
        step("get_services", lambda: _require_ok(http.get("/services")))
        step("get_book_form", lambda: _require_ok(http.get(f"/book?service_id={service_id}")))
        avail = step(
            "get_availability",
            lambda: _require_ok(http.get(f"/api/availability?service_id={service_id}")),
        )
        slots = avail.json().get("slots") or []
        if not slots:
            elapsed = round((perf_counter() - t0) * 1000, 3)
            return TrialResult(
                arm="browser_baseline",
                task="appointment_booking",
                task_success=False,
                task_failure_reason="no_slots",
                total_elapsed_ms=elapsed,
                interaction_step_count=len(steps),
                failure_class="slot",
                approval_required=False,
                approval_outcome="n/a",
                execution_outcome="error",
                steps=steps,
                meta={"organization_id": str(org), "gateway_used": False},
            )
        slot_start = slots[0]["slot_start"]
        book = step(
            "post_book",
            lambda: http.post(
                "/book",
                data={
                    "service_id": service_id,
                    "slot_start": slot_start,
                    "party_name": party_name,
                },
                follow_redirects=False,
            ),
        )
        ok = book.status_code in (303, 302)
        booking_id = None
        if ok:
            loc = book.headers.get("location") or ""
            if "/bookings/" in loc:
                booking_id = loc.rstrip("/").split("/")[-1]
                step(
                    "get_confirmation",
                    lambda: _require_ok(http.get(f"/bookings/{booking_id}")),
                )
        elapsed = round((perf_counter() - t0) * 1000, 3)
        if not ok:
            return TrialResult(
                arm="browser_baseline",
                task="appointment_booking",
                task_success=False,
                task_failure_reason=f"http_{book.status_code}",
                total_elapsed_ms=elapsed,
                interaction_step_count=len(steps),
                failure_class="baseline",
                approval_required=False,
                approval_outcome="n/a",
                execution_outcome="error",
                steps=steps,
                meta={"organization_id": str(org), "gateway_used": False},
            )
        return TrialResult(
            arm="browser_baseline",
            task="appointment_booking",
            task_success=True,
            task_failure_reason=None,
            total_elapsed_ms=elapsed,
            interaction_step_count=len(steps),
            failure_class=None,
            approval_required=False,
            approval_outcome="n/a",
            execution_outcome="success",
            steps=steps,
            meta={
                "organization_id": str(org),
                "booking_id": booking_id,
                "gateway_used": False,
            },
        )
    except Exception as exc:  # noqa: BLE001
        elapsed = round((perf_counter() - t0) * 1000, 3)
        return TrialResult(
            arm="browser_baseline",
            task="appointment_booking",
            task_success=False,
            task_failure_reason=str(exc),
            total_elapsed_ms=elapsed,
            interaction_step_count=len(steps) or 1,
            failure_class="baseline",
            approval_required=False,
            approval_outcome="n/a",
            execution_outcome="error",
            steps=steps,
            meta={"organization_id": str(org), "gateway_used": False},
        )


def _require_ok(response: Any) -> Any:
    if response.status_code >= 400:
        raise RuntimeError(f"http_{response.status_code}")
    return response
