"""FastAPI application factory."""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from agentready_gateway import __version__
from agentready_gateway.api.v1.router import build_v1_router
from agentready_gateway.container import GatewayContainer, build_container
from agentready_gateway.http.envelopes import error_envelope
from agentready_gateway.http.errors import ErrorBody


def create_app(container: GatewayContainer | None = None) -> FastAPI:
    container = container or build_container()

    app = FastAPI(
        title=container.settings.app_name,
        version=__version__,
        description=(
            "AgentReady Agent Gateway — REST binding of AAS. "
            "Control/accessibility platform; not a booking application. "
            "Human websites are independent of this process."
        ),
    )
    app.state.container = container

    @app.get("/healthz", tags=["ops"])
    def healthz() -> dict[str, str]:
        """Liveness for the control plane only. Human sites must not depend on this."""
        return {
            "status": "ok",
            "service": "agentready-gateway",
            "version": __version__,
            "aas_version": container.settings.aas_version,
        }

    app.include_router(build_v1_router(), prefix="/v1")

    @app.exception_handler(Exception)
    async def unhandled(request: Request, exc: Exception) -> JSONResponse:
        # Never leak internals to agents.
        request_id = f"req_unhandled"
        correlation = request.headers.get("x-correlation-id") or request_id
        env = error_envelope(
            request_id=request_id,
            correlation_id=correlation,
            aas_version=container.settings.aas_version,
            error=ErrorBody(
                code="INTERNAL_ERROR",
                message="Unexpected server error",
                retryable=True,
                details={},
            ),
        )
        return JSONResponse(status_code=500, content=env.model_dump())

    return app
