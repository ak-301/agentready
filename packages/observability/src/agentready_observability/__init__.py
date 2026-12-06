"""Stage 19 — lightweight observability helpers (structured log + counters)."""

from __future__ import annotations

import json
import logging
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

logger = logging.getLogger("agentready.observability")


@dataclass
class CounterStore:
    counts: dict[str, int] = field(default_factory=lambda: defaultdict(int))
    latency_ms: dict[str, list[float]] = field(default_factory=lambda: defaultdict(list))

    def inc(self, name: str, n: int = 1) -> None:
        self.counts[name] += n

    def observe_ms(self, name: str, ms: float) -> None:
        self.latency_ms[name].append(ms)

    def snapshot(self) -> dict[str, Any]:
        return {
            "counts": dict(self.counts),
            "latency_ms": {k: list(v) for k, v in self.latency_ms.items()},
        }


COUNTERS = CounterStore()


def new_correlation_id() -> str:
    return f"corr_{uuid4().hex[:16]}"


def log_event(
    *,
    event: str,
    correlation_id: str | None = None,
    request_id: str | None = None,
    action: str | None = None,
    outcome: str | None = None,
    **extra: Any,
) -> None:
    payload = {
        "event": event,
        "correlation_id": correlation_id or new_correlation_id(),
        "request_id": request_id,
        "action": action,
        "outcome": outcome,
        **extra,
    }
    logger.info(json.dumps({k: v for k, v in payload.items() if v is not None}))


def timed(metric: str):
    class _T:
        def __enter__(self_inner):
            self_inner.t0 = time.perf_counter()
            return self_inner

        def __exit__(self_inner, *args):
            ms = (time.perf_counter() - self_inner.t0) * 1000
            COUNTERS.observe_ms(metric, ms)
            COUNTERS.inc(f"{metric}.calls")

    return _T()


def alert_on_deny(code: str, *, correlation_id: str | None = None) -> dict[str, str]:
    """Minimal alert hook — records deny; does not page a vendor."""
    COUNTERS.inc("alerts.deny")
    log_event(event="alert.deny", correlation_id=correlation_id, outcome="deny", code=code)
    return {"alert": "deny", "code": code}
