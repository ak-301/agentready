"""v1 REST routes — transport binding only; domain via pipeline."""

from __future__ import annotations

import json
from typing import Any
from uuid import UUID

from fastapi import APIRouter, Header, Request
from fastapi.responses import JSONResponse

from agentready_gateway.http.envelopes import error_envelope
from agentready_gateway.http.errors import ErrorBody, denial_to_error
from agentready_gateway.http.validation import parse_business_id


def build_v1_router() -> APIRouter:
    router = APIRouter(tags=["aas-v1"])

    @router.get("/businesses/{business_id}/discovery")
    async def discovery(
        business_id: str,
        request: Request,
        x_correlation_id: str | None = Header(default=None),
        authorization: str | None = Header(default=None),
    ) -> JSONResponse:
        return _run_action(
            request,
            business_id=business_id,
            action_name="get_discovery",
            body=None,
            correlation_id=x_correlation_id,
            authorization=authorization,
        )

    @router.get("/businesses/{business_id}/capabilities")
    async def list_capabilities(
        business_id: str,
        request: Request,
        x_correlation_id: str | None = Header(default=None),
        authorization: str | None = Header(default=None),
    ) -> JSONResponse:
        return _run_action(
            request,
            business_id=business_id,
            action_name="list_capabilities",
            body=None,
            correlation_id=x_correlation_id,
            authorization=authorization,
        )

    @router.post("/businesses/{business_id}/actions/{action_name}")
    async def invoke_action(
        business_id: str,
        action_name: str,
        request: Request,
        x_correlation_id: str | None = Header(default=None),
        authorization: str | None = Header(default=None),
    ) -> JSONResponse:
        body, err = await _read_json_object(request)
        if err is not None:
            container = request.app.state.container
            env = error_envelope(
                request_id="req_invalid",
                correlation_id=x_correlation_id or "corr_invalid",
                aas_version=container.settings.aas_version,
                error=err,
            )
            return JSONResponse(status_code=400, content=env.model_dump())

        return _run_action(
            request,
            business_id=business_id,
            action_name=action_name,
            body=body,
            correlation_id=x_correlation_id,
            authorization=authorization,
        )

    return router


async def _read_json_object(request: Request) -> tuple[dict[str, Any] | None, ErrorBody | None]:
    raw = await request.body()
    if not raw:
        return None, None
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        return None, ErrorBody(
            code="VALIDATION_FAILED",
            message="Request body must be valid JSON",
            retryable=False,
            details={"component": "validation"},
        )
    if not isinstance(parsed, dict):
        return None, ErrorBody(
            code="VALIDATION_FAILED",
            message="JSON body must be an object",
            retryable=False,
            details={"component": "validation"},
        )
    return parsed, None


def _run_action(
    request: Request,
    *,
    business_id: str,
    action_name: str,
    body: dict[str, Any] | None,
    correlation_id: str | None,
    authorization: str | None,
) -> JSONResponse:
    container = request.app.state.container
    parsed = parse_business_id(business_id)
    if not isinstance(parsed, UUID):
        env = error_envelope(
            request_id="req_invalid",
            correlation_id=correlation_id or "corr_invalid",
            aas_version=container.settings.aas_version,
            error=denial_to_error(parsed),
        )
        return JSONResponse(status_code=parsed.http_status, content=env.model_dump())

    headers = {k: v for k, v in request.headers.items()}
    if authorization:
        headers["authorization"] = authorization

    outcome = container.pipeline.run(
        business_id=parsed,
        action_name=action_name,
        headers=headers,
        body=body,
        correlation_header=correlation_id,
    )
    return JSONResponse(
        status_code=outcome.http_status,
        content=outcome.envelope.model_dump(),
    )
