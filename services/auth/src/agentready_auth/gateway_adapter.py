"""Gateway Authenticator adapter — maps VerifiedIdentity → Principal (identity only)."""

from __future__ import annotations

from agentready_auth.authenticator import AuthenticationError, BearerTokenAuthenticator
from agentready_gateway.domain.types import BoundaryDenial, PipelineContext, Principal


class GatewayBearerAuthenticator:
    """
    Implements gateway Authenticator protocol.

    Does not authorize actions. Principal.attributes must never be treated as grants.
    """

    def __init__(self, inner: BearerTokenAuthenticator) -> None:
        self._inner = inner

    def authenticate(self, ctx: PipelineContext) -> Principal | BoundaryDenial:
        # Never read identity from body/params — only verified Authorization material.
        auth_header = ctx.raw_headers.get("authorization")
        nonce = ctx.raw_headers.get("x-ar-nonce")
        try:
            identity = self._inner.authenticate_bearer(
                authorization_header=auth_header,
                nonce=nonce,
            )
        except AuthenticationError as exc:
            return BoundaryDenial(
                code=exc.code,
                message=exc.message,
                http_status=exc.http_status,
                component="authn",
                details={"fail_closed": True, "stage": 9},
            )

        return Principal(
            agent_id=str(identity.agent_id),
            organization_id=identity.organization_id,
            attributes={
                # Descriptive metadata only — NOT permissions/roles/consent/approval.
                "credential_id": str(identity.credential_id),
                "agent_name": identity.agent_name,
                "authn_method": "opaque_bearer_v1",
            },
        )
