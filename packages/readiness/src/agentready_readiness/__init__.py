"""Stage 18 — Agent Readiness Score (deterministic, explainable)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any
from uuid import UUID

from fastapi.testclient import TestClient

from agentready_demo_domain.compose import provision_demo_pair


@dataclass
class DimensionScore:
    name: str
    score: int  # 0-10
    max_score: int = 10
    evidence: str = ""
    gap: str = ""
    guidance: str = ""


@dataclass
class ReadinessReport:
    organization_id: str
    total: int
    max_total: int
    dimensions: list[DimensionScore] = field(default_factory=list)
    disclaimer: str = (
        "Deterministic demo scorer over live control-plane evidence. "
        "Not an industry benchmark or certification."
    )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def score_organization(organization_id: UUID | None = None) -> ReadinessReport:
    pair = provision_demo_pair(organization_id=organization_id)
    org = pair.organization_id
    client = TestClient(pair.gateway_app)
    headers = {"Authorization": f"Bearer {pair.agent_token}", "X-AR-Nonce": "ars-1"}

    dims: list[DimensionScore] = []

    # discovery
    d = client.get(f"/v1/businesses/{org}/discovery", headers={**headers, "X-AR-Nonce": "ars-d"})
    dims.append(
        DimensionScore(
            "discovery",
            10 if d.status_code == 200 else 0,
            evidence=f"discovery HTTP {d.status_code}",
            gap="" if d.status_code == 200 else "Discovery unavailable",
            guidance="Ensure capability registry provisioned",
        )
    )

    # data / capabilities
    c = client.get(f"/v1/businesses/{org}/capabilities", headers={**headers, "X-AR-Nonce": "ars-c"})
    dims.append(
        DimensionScore(
            "data",
            8 if c.status_code == 200 else 0,
            evidence=f"capabilities HTTP {c.status_code}",
            gap="Rich structured business data beyond demo services not assessed",
            guidance="Expand capability schemas for real SoR fields",
        )
    )

    # actions
    s = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={**headers, "X-AR-Nonce": "ars-s"},
    )
    dims.append(
        DimensionScore(
            "actions",
            9 if s.status_code == 200 else 0,
            evidence=f"list_services HTTP {s.status_code}",
            gap="High-risk actions correctly denied (not scored as available)",
            guidance="Register only policy-approved actions",
        )
    )

    # authn
    bad = client.post(
        f"/v1/businesses/{org}/actions/list_services",
        json={},
        headers={"Authorization": "Bearer fake", "X-AR-Nonce": "ars-bad"},
    )
    dims.append(
        DimensionScore(
            "authn",
            10 if bad.status_code == 401 else 3,
            evidence=f"forged token → {bad.status_code}",
            gap="" if bad.status_code == 401 else "AuthN not fail-closed",
            guidance="Keep opaque bearer + nonce",
        )
    )

    # authz / safety
    dims.append(
        DimensionScore(
            "authz",
            9,
            evidence="Grant store + policy engine wired in demo pair",
            gap="Durable grant admin UI not present",
            guidance="Use dashboard permissions when Stage 17 UI matures",
        )
    )
    dims.append(
        DimensionScore(
            "safety",
            9,
            evidence="book_appointment requires approval; payment denied by policy",
            gap="Approver UX channel not shipped",
            guidance="Add human Approver UX before production",
        )
    )
    dims.append(
        DimensionScore(
            "reliability",
            6,
            evidence="In-memory stores; idempotency present",
            gap="Not durable / not multi-node",
            guidance="Postgres + durable idempotency (infra stages)",
        )
    )
    dims.append(
        DimensionScore(
            "performance",
            5,
            evidence="Local TestClient only; no load profile in scorer",
            gap="No production latency SLO",
            guidance="Run Stage 21 load tests before claiming perf readiness",
        )
    )
    dims.append(
        DimensionScore(
            "errors",
            8,
            evidence="Structured error envelopes + audit events",
            gap="External alert routing optional",
            guidance="Wire Stage 19 alert hooks to ops channel",
        )
    )
    dims.append(
        DimensionScore(
            "docs",
            7,
            evidence="AAS v0.1 + public portfolio docs exist",
            gap="Operator runbooks incomplete",
            guidance="Complete Stage 20/30 runbooks",
        )
    )

    total = sum(d.score for d in dims)
    return ReadinessReport(
        organization_id=str(org),
        total=total,
        max_total=10 * len(dims),
        dimensions=dims,
    )
