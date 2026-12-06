"""Stage 21 — simple load measurement against critical paths (local)."""

from __future__ import annotations

import json
import statistics
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from uuid import uuid4

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair

_REPO = Path(__file__).resolve().parents[1]
OUT = _REPO / "research" / "performance"


@dataclass
class PathStats:
    path: str
    n: int
    p50_ms: float
    p95_ms: float
    mean_ms: float
    errors: int


def _pct(xs: list[float], p: float) -> float:
    if not xs:
        return 0.0
    s = sorted(xs)
    idx = min(len(s) - 1, max(0, int(round((p / 100) * (len(s) - 1)))))
    return round(s[idx], 3)


def run_load(*, iterations: int = 30) -> dict:
    pair = provision_demo_pair(organization_id=uuid4())
    client = TestClient(pair.gateway_app)
    org = pair.organization_id

    def hdr():
        return {"Authorization": f"Bearer {pair.agent_token}", "X-AR-Nonce": str(uuid4())}

    results: list[PathStats] = []

    def measure(name: str, fn) -> None:
        times: list[float] = []
        errors = 0
        for _ in range(iterations):
            t0 = perf_counter()
            try:
                r = fn()
                if getattr(r, "status_code", 200) >= 400:
                    errors += 1
            except Exception:
                errors += 1
            times.append((perf_counter() - t0) * 1000)
        results.append(
            PathStats(
                path=name,
                n=iterations,
                p50_ms=_pct(times, 50),
                p95_ms=_pct(times, 95),
                mean_ms=round(statistics.mean(times), 3),
                errors=errors,
            )
        )

    measure("discovery", lambda: client.get(f"/v1/businesses/{org}/discovery", headers=hdr()))
    measure(
        "list_services",
        lambda: client.post(f"/v1/businesses/{org}/actions/list_services", json={}, headers=hdr()),
    )
    measure(
        "check_availability",
        lambda: client.post(
            f"/v1/businesses/{org}/actions/check_availability",
            json={"params": {"service_id": "svc_consult"}},
            headers=hdr(),
        ),
    )
    # auth fail path
    measure(
        "auth_denied",
        lambda: client.post(
            f"/v1/businesses/{org}/actions/list_services",
            json={},
            headers={"Authorization": "Bearer x", "X-AR-Nonce": str(uuid4())},
        ),
    )
    # prepare (write-ish)
    measure(
        "prepare_booking",
        lambda: client.post(
            f"/v1/businesses/{org}/actions/prepare_booking",
            json={"params": {"service_id": "svc_consult", "slot_start": "2099-01-01T10:00:00Z"}},
            headers=hdr(),
        ),
    )

    payload = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "iterations": iterations,
        "paths": [asdict(r) for r in results],
        "bottlenecks": sorted(results, key=lambda r: r.p95_ms, reverse=True)[0].path if results else None,
        "caching_db_notes": (
            "In-memory registry/auth/approval/idempotency. No distributed cache. "
            "Postgres durability still future. Numbers are local TestClient — not prod SLOs."
        ),
        "disclaimer": "Measured locally; do not advertise as production capacity.",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"load_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.json"
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    payload["result_path"] = str(path)
    return payload


if __name__ == "__main__":
    print(json.dumps(run_load(), indent=2))
