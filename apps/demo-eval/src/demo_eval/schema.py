"""Trial metric schema (ADR-027). Optional LLM fields stay N/A — never invent or coerce to 0."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

# Sentinel for non-applicable optional LLM metrics (not the integer 0).
NA: Literal["N/A"] = "N/A"

FailureClass = str | None
ApprovalOutcome = Literal["pending", "approved", "rejected", "n/a"]
ExecutionOutcome = Literal["success", "denied", "error", "n/a"]


@dataclass
class TrialResult:
    """One measured trial for one experiment arm."""

    arm: Literal["agentready", "browser_baseline"]
    task: str
    task_success: bool
    task_failure_reason: str | None
    total_elapsed_ms: float
    interaction_step_count: int
    failure_class: FailureClass
    approval_required: bool
    approval_outcome: ApprovalOutcome
    execution_outcome: ExecutionOutcome
    steps: list[dict[str, Any]] = field(default_factory=list)
    # Optional LLM metrics — must be NA for Stage 15 non-LLM demo
    tokens: Literal["N/A"] = NA
    model_calls: Literal["N/A"] = NA
    llm_cost: Literal["N/A"] = NA
    meta: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
