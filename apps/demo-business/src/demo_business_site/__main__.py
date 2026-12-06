"""Run the independent human website.

  python -m demo_business_site
"""

from __future__ import annotations

import os
from uuid import UUID

import uvicorn

from demo_business_site.app import create_human_site


def main() -> None:
    org = UUID(os.environ.get("DEMO_ORG_ID", "00000000-0000-4000-8000-000000000012"))
    app = create_human_site(organization_id=org)
    host = os.environ.get("DEMO_SITE_HOST", "127.0.0.1")
    port = int(os.environ.get("DEMO_SITE_PORT", "8080"))
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
