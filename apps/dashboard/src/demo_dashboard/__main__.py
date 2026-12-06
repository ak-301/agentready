"""Run demo dashboard (requires composed pair in-process for Stage 17 demo)."""

from __future__ import annotations

import os

import uvicorn

from demo_dashboard.app import provision_dashboard


def main() -> None:
    _pair, app = provision_dashboard()
    host = os.environ.get("DASHBOARD_HOST", "127.0.0.1")
    port = int(os.environ.get("DASHBOARD_PORT", "8090"))
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
