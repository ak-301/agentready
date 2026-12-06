"""Redact secrets before persisting experiment results."""

from __future__ import annotations

from typing import Any

from demo_eval.schema import NA

# LLM metric metadata keys (Stage 15 non-LLM demo uses literal "N/A").
# These must NOT be blanked solely because the key contains "token".
_LLM_METRIC_KEYS = frozenset({"tokens", "model_calls", "llm_cost"})

_SENSITIVE_KEY_FRAGMENTS = (
    "token",
    "authorization",
    "password",
    "passwd",
    "secret",
    "api_key",
    "apikey",
    "private_key",
    "credential",
    "bearer",
)


def _is_sensitive_key(key: str) -> bool:
    k = key.lower().replace("-", "_")
    return any(frag in k for frag in _SENSITIVE_KEY_FRAGMENTS)


def _is_secret_like(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    if value.startswith(("ar_agt_", "Bearer ")):
        return True
    if value == "[REDACTED]":
        return False
    return False


def redact(value: Any) -> Any:
    """
    Recursively redact sensitive keys; never leave bearer tokens in payloads.

    Metric metadata exception: keys tokens / model_calls / llm_cost keep the
    literal value "N/A" for non-LLM experiments. Any secret-like value under
    those keys is still redacted.
    """
    if isinstance(value, dict):
        out: dict[str, Any] = {}
        for k, v in value.items():
            key = str(k)
            if key in _LLM_METRIC_KEYS:
                if v == NA or v == "N/A":
                    out[k] = NA
                elif _is_secret_like(v):
                    out[k] = "[REDACTED]"
                else:
                    # Unexpected non-N/A metric value: do not invent numbers;
                    # redact if key is otherwise sensitive-shaped material.
                    out[k] = "[REDACTED]" if _is_sensitive_key(key) else redact(v)
            elif _is_sensitive_key(key):
                out[k] = "[REDACTED]"
            else:
                out[k] = redact(v)
        return out
    if isinstance(value, list):
        return [redact(v) for v in value]
    if _is_secret_like(value):
        return "[REDACTED]"
    return value
