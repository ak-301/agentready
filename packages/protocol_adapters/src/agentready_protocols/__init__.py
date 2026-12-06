"""Stage 24 — protocol adapter interface + REST binding over AAS Gateway."""

from __future__ import annotations

from typing import Any, Protocol
from uuid import UUID, uuid4

from fastapi.testclient import TestClient


class AgentProtocolAdapter(Protocol):
    """Protocol-agnostic adapter surface — core remains AAS/REST."""

    def discover(self, organization_id: UUID) -> dict[str, Any]: ...

    def invoke(self, organization_id: UUID, action: str, params: dict[str, Any]) -> dict[str, Any]: ...


class RestAasAdapter:
    """One working adapter: thin client over existing REST AAS Gateway."""

    def __init__(self, http: TestClient, *, token: str) -> None:
        self._http = http
        self._token = token

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self._token}", "X-AR-Nonce": str(uuid4())}

    def discover(self, organization_id: UUID) -> dict[str, Any]:
        r = self._http.get(
            f"/v1/businesses/{organization_id}/discovery",
            headers=self._headers(),
        )
        r.raise_for_status()
        return r.json()

    def invoke(self, organization_id: UUID, action: str, params: dict[str, Any]) -> dict[str, Any]:
        headers = self._headers()
        if action == "book_appointment":
            headers["Idempotency-Key"] = str(uuid4())
        r = self._http.post(
            f"/v1/businesses/{organization_id}/actions/{action}",
            json={"params": params},
            headers=headers,
        )
        return r.json()


# Mapping note (AAS above transport):
# discover → GET /discovery
# invoke(action) → POST /actions/{action}
# AuthN/AuthZ/Policy/Approval remain in Gateway — adapter must not bypass.
