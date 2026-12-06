"""HTTP wrappers for AgentReady Gateway AAS actions."""

from __future__ import annotations

from typing import Any, Protocol
from uuid import UUID, uuid4


class HttpTransport(Protocol):
    """Minimal subset shared by httpx.Client and fastapi.testclient.TestClient."""

    def get(self, url: str, *, headers: dict[str, str] | None = None) -> Any: ...

    def post(
        self,
        url: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any: ...


class AgentReadyError(RuntimeError):
    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        code: str | None = None,
        body: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.body = body or {}


class GatewayAgentClient:
    """Authenticated agent client for one business (organization)."""

    def __init__(
        self,
        *,
        http: HttpTransport,
        organization_id: UUID | str,
        token: str,
        base_path: str = "",
    ) -> None:
        self._http = http
        self.organization_id = str(organization_id)
        self._token = token
        self._base = base_path.rstrip("/")

    def _headers(self, *, idempotency_key: str | None = None) -> dict[str, str]:
        headers = {
            "Authorization": f"Bearer {self._token}",
            "X-AR-Nonce": str(uuid4()),
        }
        if idempotency_key:
            headers["Idempotency-Key"] = idempotency_key
        return headers

    def _biz(self, suffix: str) -> str:
        return f"{self._base}/v1/businesses/{self.organization_id}{suffix}"

    def _unwrap(self, response: Any, *, expect_ok: bool = True) -> dict[str, Any]:
        body = response.json()
        if expect_ok and response.status_code >= 400:
            err = (body or {}).get("error") or {}
            raise AgentReadyError(
                err.get("message") or f"HTTP {response.status_code}",
                status_code=response.status_code,
                code=err.get("code"),
                body=body,
            )
        return body

    def get_discovery(self) -> dict[str, Any]:
        return self._unwrap(self._http.get(self._biz("/discovery"), headers=self._headers()))

    def list_capabilities(self) -> dict[str, Any]:
        return self._unwrap(self._http.get(self._biz("/capabilities"), headers=self._headers()))

    def list_services(self) -> dict[str, Any]:
        return self._unwrap(
            self._http.post(self._biz("/actions/list_services"), json={}, headers=self._headers())
        )

    def check_availability(self, *, service_id: str) -> dict[str, Any]:
        return self._unwrap(
            self._http.post(
                self._biz("/actions/check_availability"),
                json={"params": {"service_id": service_id}},
                headers=self._headers(),
            )
        )

    def prepare_booking(
        self,
        *,
        service_id: str,
        slot_start: str,
        party: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        params: dict[str, Any] = {"service_id": service_id, "slot_start": slot_start}
        if party is not None:
            params["party"] = party
        return self._unwrap(
            self._http.post(
                self._biz("/actions/prepare_booking"),
                json={"params": params},
                headers=self._headers(),
            )
        )

    def book_appointment(
        self,
        *,
        approval_id: str,
        service_id: str,
        slot_start: str,
        idempotency_key: str,
        expect_ok: bool = True,
    ) -> dict[str, Any]:
        return self._unwrap(
            self._http.post(
                self._biz("/actions/book_appointment"),
                json={
                    "params": {
                        "approval_id": approval_id,
                        "service_id": service_id,
                        "slot_start": slot_start,
                    }
                },
                headers=self._headers(idempotency_key=idempotency_key),
            ),
            expect_ok=expect_ok,
        )
