"""Security — Stage 15 eval must not leak tokens or bypass control plane."""

from pathlib import Path

from demo_eval.arm_a import run_agentready_trial
from demo_eval.compare import run_comparison
from demo_eval.redact import redact


def test_agentready_trial_meta_has_no_token() -> None:
    trial = run_agentready_trial()
    blob = str(trial.to_dict())
    assert "ar_agt_" not in blob
    assert trial.meta.get("lab_approve_fixture") is True


def test_written_comparison_has_no_secrets(tmp_path: Path) -> None:
    summary = run_comparison(trials=1, write=True, base_dir=tmp_path, include_deny_without_approve=False)
    for p in summary.paths:
        text = Path(p).read_text(encoding="utf-8")
        assert "ar_agt_" not in text
        assert "Bearer " not in text
        assert '"tokens": "N/A"' in text
        assert '"model_calls": "N/A"' in text
        assert '"llm_cost": "N/A"' in text
        assert "password" not in text.lower() or "[REDACTED]" in text


def test_redact_blocks_injected_token_fields() -> None:
    dirty = {"result": {"access_token": "ar_agt_leak", "booking_id": "b1"}}
    clean = redact(dirty)
    assert clean["result"]["access_token"] == "[REDACTED]"
    assert clean["result"]["booking_id"] == "b1"
