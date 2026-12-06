"""CLI: demo-ux-regression"""

from __future__ import annotations

import argparse
import json

from demo_ux import run_full_ux_regression


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Stage 16 human UX regression checks")
    p.add_argument("--no-write", action="store_true")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    result = run_full_ux_regression(write=not args.no_write)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"before_ok={result['before']['all_ok']} after_ok={result['after']['all_ok']}")
        print(f"regressions={result['comparison']['regressions']}")
        if result.get("result_path"):
            print(result["result_path"])
    return 0 if result["comparison"]["before_all_ok"] and result["comparison"]["after_all_ok"] and not result["comparison"]["regressions"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
