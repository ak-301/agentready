"""Integration — Stage 15 comparison harness."""

from pathlib import Path

from demo_eval import run_comparison
from demo_eval.schema import NA


def test_comparison_both_arms_succeed(tmp_path: Path) -> None:
    summary = run_comparison(
        trials=1,
        write=True,
        include_deny_without_approve=True,
        base_dir=tmp_path,
    )
    arms = {t.arm for t in summary.trials}
    assert "agentready" in arms
    assert "browser_baseline" in arms

    a = next(t for t in summary.trials if t.arm == "agentready" and t.task_success)
    b = next(t for t in summary.trials if t.arm == "browser_baseline")
    deny = next(t for t in summary.trials if t.failure_class == "approval")

    assert a.task_success is True
    assert a.approval_required is True
    assert a.approval_outcome == "approved"
    assert a.tokens == NA
    assert a.meta.get("control_plane") is True
    assert "token" not in a.meta

    assert b.task_success is True
    assert b.approval_required is False
    assert b.meta.get("gateway_used") is False
    assert b.tokens == NA

    assert deny.task_success is False
    assert deny.execution_outcome == "denied"

    assert summary.paths
    for p in summary.paths:
        text = Path(p).read_text(encoding="utf-8")
        assert "ar_agt_" not in text
        assert "Bearer " not in text
        assert "N/A" in text
        assert '"tokens": "N/A"' in text or '"tokens":"N/A"' in text.replace(" ", "")
