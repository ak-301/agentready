"""Unit — Stage 15 metric schema and redaction."""

from demo_eval.redact import redact
from demo_eval.schema import NA, TrialResult


def test_optional_llm_metrics_are_na_not_zero() -> None:
    t = TrialResult(
        arm="agentready",
        task="appointment_booking",
        task_success=True,
        task_failure_reason=None,
        total_elapsed_ms=1.0,
        interaction_step_count=1,
        failure_class=None,
        approval_required=True,
        approval_outcome="approved",
        execution_outcome="success",
    )
    d = t.to_dict()
    assert d["tokens"] == NA
    assert d["model_calls"] == NA
    assert d["llm_cost"] == NA
    assert d["tokens"] != 0


def test_redact_bearer_and_token_keys() -> None:
    payload = {
        "agent_token": "ar_agt_secretvalue",
        "Authorization": "Bearer ar_agt_secretvalue",
        "nested": {"password": "x", "ok": 1},
        "steps": [{"detail": "fine"}],
    }
    out = redact(payload)
    assert out["agent_token"] == "[REDACTED]"
    assert out["Authorization"] == "[REDACTED]"
    assert out["nested"]["password"] == "[REDACTED]"
    assert out["nested"]["ok"] == 1
    assert "ar_agt_" not in str(out)


def test_redact_preserves_llm_metric_na() -> None:
    payload = {
        "tokens": NA,
        "model_calls": NA,
        "llm_cost": NA,
        "agent_token": "ar_agt_secret",
        "access_token": "ar_agt_leak",
    }
    out = redact(payload)
    assert out["tokens"] == "N/A"
    assert out["model_calls"] == "N/A"
    assert out["llm_cost"] == "N/A"
    assert out["tokens"] != 0
    assert out["agent_token"] == "[REDACTED]"
    assert out["access_token"] == "[REDACTED]"


def test_redact_secret_under_tokens_metric_still_redacted() -> None:
    out = redact({"tokens": "ar_agt_should_not_persist"})
    assert out["tokens"] == "[REDACTED]"
