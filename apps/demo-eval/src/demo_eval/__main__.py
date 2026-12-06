"""CLI: demo-eval — Stage 15 comparison driver."""

from __future__ import annotations

import argparse
import json
import sys

from demo_eval.compare import run_comparison


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="AgentReady Stage 15 eval: AgentReady vs scripted browser baseline"
    )
    parser.add_argument("--trials", type=int, default=1, help="Paired trial count")
    parser.add_argument(
        "--no-write",
        action="store_true",
        help="Do not write research/experiments JSON",
    )
    parser.add_argument(
        "--skip-deny",
        action="store_true",
        help="Skip AgentReady deny-without-approve measurement",
    )
    parser.add_argument("--json", action="store_true", help="Print summary JSON")
    args = parser.parse_args(argv)

    summary = run_comparison(
        trials=args.trials,
        write=not args.no_write,
        include_deny_without_approve=not args.skip_deny,
    )
    if args.json:
        print(json.dumps(summary.to_dict(), indent=2))
    else:
        print(f"run_id: {summary.run_id}")
        for t in summary.trials:
            print(
                f"  arm={t.arm} success={t.task_success} "
                f"ms={t.total_elapsed_ms} steps={t.interaction_step_count} "
                f"tokens={t.tokens}"
            )
        if summary.paths:
            print("wrote:")
            for p in summary.paths:
                print(f"  {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
