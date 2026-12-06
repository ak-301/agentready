"""Step timing recorder for demo-agent runs (not a formal benchmark harness)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from time import perf_counter
from typing import Any


@dataclass(slots=True)
class StepTiming:
    step: str
    duration_ms: float
    ok: bool
    detail: str | None = None


@dataclass
class FlowMetrics:
    """Measured client-side step timings for one flow run."""

    steps: list[StepTiming] = field(default_factory=list)
    browser_baseline_ms: float | None = None
    baseline_note: str = (
        "Browser baseline not available in Stage 13; deferred to Stage 15 evaluation."
    )

    def record(self, step: str, started: float, *, ok: bool, detail: str | None = None) -> None:
        self.steps.append(
            StepTiming(
                step=step,
                duration_ms=round((perf_counter() - started) * 1000, 3),
                ok=ok,
                detail=detail,
            )
        )

    @property
    def total_ms(self) -> float:
        return round(sum(s.duration_ms for s in self.steps), 3)

    def as_dict(self) -> dict[str, Any]:
        return {
            "steps": [asdict(s) for s in self.steps],
            "total_ms": self.total_ms,
            "browser_baseline_ms": self.browser_baseline_ms,
            "baseline_note": self.baseline_note,
        }
