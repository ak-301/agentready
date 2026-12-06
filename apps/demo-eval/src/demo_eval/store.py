"""File-based experiment result store under research/experiments/."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from demo_eval.redact import redact

# Repo root: apps/demo-eval/src/demo_eval/store.py → parents[4]
_REPO_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_EXPERIMENTS_DIR = _REPO_ROOT / "research" / "experiments"


def experiments_dir(base: Path | None = None) -> Path:
    d = base or DEFAULT_EXPERIMENTS_DIR
    d.mkdir(parents=True, exist_ok=True)
    return d


def write_result(
    payload: dict[str, Any],
    *,
    prefix: str = "trial",
    base_dir: Path | None = None,
) -> Path:
    """Write redacted JSON; returns path. Caller must not include raw tokens."""
    safe = redact(payload)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = experiments_dir(base_dir) / f"{prefix}_{stamp}_{uuid4().hex[:8]}.json"
    path.write_text(json.dumps(safe, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path
