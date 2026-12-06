"""Stage 16 UX regression tests."""

from pathlib import Path

from demo_ux import run_dual_interface_human_checks, run_full_ux_regression, run_human_only_checks


def test_human_only_ux_checks_pass() -> None:
    r = run_human_only_checks()
    assert r.to_dict()["all_ok"], [c for c in r.checks if not c.ok]


def test_dual_interface_human_checks_pass() -> None:
    r = run_dual_interface_human_checks()
    assert r.to_dict()["all_ok"], [c for c in r.checks if not c.ok]


def test_no_regression_between_modes(tmp_path: Path) -> None:
    payload = run_full_ux_regression(write=True, out_dir=tmp_path)
    assert payload["comparison"]["regressions"] == []
    assert payload["before"]["all_ok"]
    assert payload["after"]["all_ok"]
    assert payload["comparison"]["visual_brand_before"] is True
    assert payload["comparison"]["visual_brand_after"] is True
