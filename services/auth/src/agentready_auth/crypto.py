"""Token hashing and generation. Platform-issued opaque tokens only."""

from __future__ import annotations

import hashlib
import hmac
import secrets


TOKEN_PREFIX = "ar_agt_"


def generate_opaque_token() -> str:
    """Platform-minted opaque bearer token. Contains no identity claims."""
    return TOKEN_PREFIX + secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """Store only hashes. SHA-256 hex digest."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def looks_like_self_minted_jwt(token: str) -> bool:
    """Agents must not present self-minted JWTs as AgentReady credentials."""
    # Compact JWT: header.payload.sig
    parts = token.split(".")
    return len(parts) == 3 and all(parts) and token.startswith("eyJ")


def constant_time_hash_equal(a: str, b: str) -> bool:
    return hmac.compare_digest(a, b)
