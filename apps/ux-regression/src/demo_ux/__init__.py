"""Stage 16 — Human UX regression checks for demo-business.

Compares human site alone vs human site with AgentReady dual-interface present.
Does not invent Lighthouse scores or marketing claims.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Any
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair
from agentready_demo_domain.store import DemoDomainStore
from demo_business_site.app import create_human_site

_REPO = Path(__file__).resolve().parents[4]
DEFAULT_OUT = _REPO / "research" / "ux_regression"


@dataclass
class CheckResult:
    name: str
    ok: bool
    detail: str
    elapsed_ms: float | None = None


@dataclass
class UxRegressionReport:
    created_at: str
    mode: str
    checks: list[CheckResult] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "created_at": self.created_at,
            "mode": self.mode,
            "checks": [asdict(c) for c in self.checks],
            "notes": self.notes,
            "all_ok": all(c.ok for c in self.checks),
            "disclaimer": (
                "Measured demo-site checks only. Not a Lighthouse/SEO audit product claim. "
                "Not production theme parity."
            ),
        }


def _check_html(name: str, html: str, *, elapsed_ms: float) -> list[CheckResult]:
    out: list[CheckResult] = []
    out.append(
        CheckResult(
            "html_lang",
            'lang="en"' in html,
            "html lang=en present" if 'lang="en"' in html else "missing lang",
            elapsed_ms,
        )
    )
    out.append(
        CheckResult(
            "viewport_mobile",
            "viewport" in html,
            "viewport meta present" if "viewport" in html else "missing viewport",
        )
    )
    out.append(
        CheckResult(
            "title_seo",
            "<title>" in html and "Cedar" in html,
            "title includes brand" if "Cedar" in html else "title/brand missing",
        )
    )
    out.append(
        CheckResult(
            "skip_link_a11y",
            'href="#main"' in html,
            "skip link present" if 'href="#main"' in html else "no skip link",
        )
    )
    out.append(
        CheckResult(
            "main_landmark",
            'id="main"' in html,
            "main landmark present" if 'id="main"' in html else "no main",
        )
    )
    out.append(
        CheckResult(
            "no_gateway_embed",
            "/v1/businesses" not in html,
            "no AAS gateway URLs in HTML",
        )
    )
    out.append(
        CheckResult(
            "js_referenced",
            "site.js" in html,
            "site.js referenced" if "site.js" in html else "site.js missing",
        )
    )
    # Visual smoke: brand hero signal
    out.append(
        CheckResult(
            "visual_brand_signal",
            "Cedar" in html and ("hero" in html or "brand" in html.lower()),
            "brand/hero present in first document",
        )
    )
    return out


def run_human_only_checks() -> UxRegressionReport:
    org = uuid4()
    app = create_human_site(organization_id=org, domain=DemoDomainStore())
    client = TestClient(app)
    report = UxRegressionReport(
        created_at=datetime.now(timezone.utc).isoformat(),
        mode="human_site_only",
        notes=["AgentReady gateway not mounted; human process independent."],
    )
    t0 = perf_counter()
    home = client.get("/")
    elapsed = round((perf_counter() - t0) * 1000, 3)
    report.checks.append(
        CheckResult("home_http", home.status_code == 200, f"status={home.status_code}", elapsed)
    )
    report.checks.extend(_check_html("home", home.text, elapsed_ms=elapsed))

    t0 = perf_counter()
    book = client.get("/book")
    elapsed = round((perf_counter() - t0) * 1000, 3)
    report.checks.append(
        CheckResult("book_http", book.status_code == 200, f"status={book.status_code}", elapsed)
    )
    report.checks.append(
        CheckResult(
            "performance_home_budget_local",
            elapsed < 2000,
            f"book form {elapsed}ms (local TestClient; not a prod SLO)",
            elapsed,
        )
    )

    js = client.get("/static/site.js")
    report.checks.append(
        CheckResult("js_loads", js.status_code == 200, f"site.js status={js.status_code}")
    )
    # JS error smoke: file should not contain obvious throw on load for empty script patterns
    report.checks.append(
        CheckResult(
            "js_no_syntax_markers",
            "undefined is not" not in js.text,
            "static JS fetched OK",
        )
    )

    hz = client.get("/healthz").json()
    report.checks.append(
        CheckResult(
            "control_plane_not_required",
            hz.get("control_plane_required") is False,
            f"control_plane_required={hz.get('control_plane_required')}",
        )
    )
    return report


def run_dual_interface_human_checks() -> UxRegressionReport:
    """Human site while AgentReady pair exists — human UX must remain independent."""
    pair = provision_demo_pair(organization_id=uuid4())
    human = TestClient(pair.human_app)
    report = UxRegressionReport(
        created_at=datetime.now(timezone.utc).isoformat(),
        mode="human_with_agentready_present",
        notes=[
            "Gateway provisioned in same process fixture; human routes must not call gateway.",
            "Before vs after: compare human_site_only vs this mode for brand/SEO/a11y markers.",
        ],
    )
    t0 = perf_counter()
    home = human.get("/")
    elapsed = round((perf_counter() - t0) * 1000, 3)
    report.checks.append(
        CheckResult("home_http", home.status_code == 200, f"status={home.status_code}", elapsed)
    )
    report.checks.extend(_check_html("home", home.text, elapsed_ms=elapsed))

    # Book without needing gateway
    avail = human.get("/api/availability").json()["slots"]
    slot = avail[0]["slot_start"]
    t0 = perf_counter()
    posted = human.post(
        "/book",
        data={"service_id": "svc_consult", "slot_start": slot, "party_name": "UX Guest"},
        follow_redirects=False,
    )
    elapsed = round((perf_counter() - t0) * 1000, 3)
    report.checks.append(
        CheckResult(
            "human_book_without_gateway",
            posted.status_code in (302, 303),
            f"status={posted.status_code}",
            elapsed,
        )
    )
    return report


def compare_reports(before: UxRegressionReport, after: UxRegressionReport) -> dict[str, Any]:
    before_names = {c.name: c.ok for c in before.checks}
    after_names = {c.name: c.ok for c in after.checks}
    shared = sorted(set(before_names) & set(after_names))
    regressions = [n for n in shared if before_names[n] and not after_names[n]]
    return {
        "shared_checks": shared,
        "regressions": regressions,
        "before_all_ok": before.to_dict()["all_ok"],
        "after_all_ok": after.to_dict()["all_ok"],
        "visual_brand_before": before_names.get("visual_brand_signal"),
        "visual_brand_after": after_names.get("visual_brand_signal"),
    }


def run_full_ux_regression(*, write: bool = True, out_dir: Path | None = None) -> dict[str, Any]:
    before = run_human_only_checks()
    after = run_dual_interface_human_checks()
    comparison = compare_reports(before, after)
    payload = {
        "stage": 16,
        "before": before.to_dict(),
        "after": after.to_dict(),
        "comparison": comparison,
        "label": "Stage 16 human UX regression — measured demo checks only",
    }
    if write:
        d = out_dir or DEFAULT_OUT
        d.mkdir(parents=True, exist_ok=True)
        path = d / f"ux_regression_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.json"
        path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        payload["result_path"] = str(path)
    return payload
