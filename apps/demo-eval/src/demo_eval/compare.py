"""Comparison driver — Arm A vs Arm B (same task family)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from demo_eval.arm_a import run_agentready_deny_without_approve_trial, run_agentready_trial
from demo_eval.arm_b import run_browser_baseline_trial
from demo_eval.schema import TrialResult
from demo_eval.store import write_result


@dataclass
class ComparisonSummary:
    run_id: str
    created_at: str
    task: str
    trials: list[TrialResult] = field(default_factory=list)
    paths: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "created_at": self.created_at,
            "task": self.task,
            "aas_demo_workflow_only": True,
            "llm_gui_agent": False,
            "note": (
                "Honest measurement only. tokens/model_calls/llm_cost are N/A "
                "for non-LLM Stage 15 demo — not zero."
            ),
            "trials": [t.to_dict() for t in self.trials],
            "result_paths": self.paths,
        }


def run_comparison(
    *,
    trials: int = 1,
    write: bool = True,
    include_deny_without_approve: bool = True,
    base_dir: Path | None = None,
) -> ComparisonSummary:
    """
    Run N paired AgentReady + browser baseline trials on independent fixtures.

    Does not invent aggregate marketing claims — stores raw trial metrics only.
    """
    if trials < 1:
        raise ValueError("trials must be >= 1")

    run_id = f"cmp_{uuid4().hex[:12]}"
    summary = ComparisonSummary(
        run_id=run_id,
        created_at=datetime.now(timezone.utc).isoformat(),
        task="appointment_booking",
    )

    for i in range(trials):
        a = run_agentready_trial()
        b = run_browser_baseline_trial()
        summary.trials.extend([a, b])
        if write:
            path = write_result(
                {
                    "run_id": run_id,
                    "pair_index": i,
                    "agentready": a.to_dict(),
                    "browser_baseline": b.to_dict(),
                },
                prefix=f"comparison_{run_id}_pair{i}",
                base_dir=base_dir,
            )
            summary.paths.append(str(path))

    if include_deny_without_approve:
        deny = run_agentready_deny_without_approve_trial()
        summary.trials.append(deny)
        if write:
            path = write_result(
                {"run_id": run_id, "agentready_deny_without_approve": deny.to_dict()},
                prefix=f"comparison_{run_id}_deny",
                base_dir=base_dir,
            )
            summary.paths.append(str(path))

    if write:
        path = write_result(
            summary.to_dict(),
            prefix=f"comparison_{run_id}_summary",
            base_dir=base_dir,
        )
        summary.paths.append(str(path))

    return summary
