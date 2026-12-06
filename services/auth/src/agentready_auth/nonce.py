"""Nonce-based replay protection for authenticated agent requests."""

from __future__ import annotations

import time
from uuid import UUID


class NonceReplayGuard:
    """
    Reject reused nonces for an agent within a TTL window.

    Stage 9: require X-AR-Nonce on authenticated calls. This is request replay
    protection — complementary to token expiry/revocation. Not AuthZ.
    """

    def __init__(self, *, ttl_seconds: int = 600) -> None:
        self._ttl = ttl_seconds
        # (agent_id, nonce) -> expires_at_epoch
        self._seen: dict[tuple[str, str], float] = {}

    def _purge(self, now: float) -> None:
        dead = [k for k, exp in self._seen.items() if exp <= now]
        for k in dead:
            del self._seen[k]

    def check_and_remember(self, *, agent_id: UUID, nonce: str) -> bool:
        """Return True if nonce is fresh; False if replay."""
        now = time.time()
        self._purge(now)
        key = (str(agent_id), nonce.strip())
        if not key[1]:
            return False
        if key in self._seen:
            return False
        self._seen[key] = now + self._ttl
        return True
