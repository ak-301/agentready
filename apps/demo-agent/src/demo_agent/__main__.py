"""CLI entry for the Stage 13 demo agent.

  demo-agent --base-url http://127.0.0.1:8000 --org-id <uuid> --token <opaque>
"""

from __future__ import annotations

import argparse
import json
import os
import sys

import httpx

from demo_agent.client import AgentReadyError, GatewayAgentClient
from demo_agent.flow import run_booking_flow


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="AgentReady Stage 13 demo agent (AAS booking demonstration workflow)"
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("AGENTREADY_BASE_URL", "http://127.0.0.1:8000"),
        help="Gateway base URL",
    )
    parser.add_argument(
        "--org-id",
        default=os.environ.get("DEMO_ORG_ID", "00000000-0000-4000-8000-000000000012"),
        help="Business / organization UUID",
    )
    parser.add_argument(
        "--token",
        default=os.environ.get("AGENTREADY_AGENT_TOKEN"),
        help="Opaque platform agent token (or set AGENTREADY_AGENT_TOKEN)",
    )
    parser.add_argument("--service-id", default="svc_consult")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print metrics + result as JSON",
    )
    args = parser.parse_args(argv)

    if not args.token:
        print(
            "error: --token or AGENTREADY_AGENT_TOKEN is required",
            file=sys.stderr,
        )
        return 2

    with httpx.Client(base_url=args.base_url.rstrip("/"), timeout=30.0) as http:
        client = GatewayAgentClient(
            http=http,
            organization_id=args.org_id,
            token=args.token,
        )
        try:
            # No approve hook on CLI — agent cannot self-approve.
            result = run_booking_flow(
                client,
                service_id=args.service_id,
                approve=None,
                attempt_book_before_approve=True,
            )
        except AgentReadyError as exc:
            print(f"error: {exc} (code={exc.code})", file=sys.stderr)
            if args.json and exc.body:
                print(json.dumps(exc.body, indent=2))
            return 1

    payload = {
        "stopped_before_approve": result.stopped_before_approve,
        "approval_id": result.approval_id,
        "service_id": result.service_id,
        "slot_start": result.slot_start,
        "booking_id": result.booking_id,
        "status": result.status,
        "metrics": result.metrics.as_dict(),
        "next_step": (
            "Approve via ApprovalLifecycle / future Approver UX, then call book_appointment "
            "with the same approval_id, service_id, and slot_start."
            if result.stopped_before_approve
            else "confirmed"
        ),
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print("Demo agent flow (Stage 13)")
        print(f"  service_id:   {result.service_id}")
        print(f"  slot_start:   {result.slot_start}")
        print(f"  approval_id:  {result.approval_id}")
        print(f"  metrics_ms:   {result.metrics.total_ms}")
        if result.stopped_before_approve:
            print("  status:       STOPPED — human approval required (agent cannot self-approve)")
            print(payload["next_step"])
        else:
            print(f"  booking_id:   {result.booking_id}")
            print(f"  status:       {result.status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
