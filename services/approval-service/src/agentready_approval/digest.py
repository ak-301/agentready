"""Canonical parameter digest for approval binding."""

from __future__ import annotations

import hashlib
import json
from typing import Any

# Fields bound into digests for known execute actions (exclude approval_id itself).
_BOUND_KEYS: dict[str, tuple[str, ...]] = {
    "book_appointment": ("service_id", "slot_start", "party"),
}


def bound_params(requested_action: str, params: dict[str, Any]) -> dict[str, Any]:
    keys = _BOUND_KEYS.get(requested_action)
    if keys is None:
        return {
            k: v
            for k, v in sorted(params.items())
            if k not in ("approval_id", "approved", "decision", "permissions", "grants", "policy")
        }
    out: dict[str, Any] = {}
    for k in keys:
        if k in params and params[k] is not None:
            out[k] = params[k]
    return out


def parameter_digest(requested_action: str, params: dict[str, Any]) -> str:
    payload = bound_params(requested_action, params)
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
