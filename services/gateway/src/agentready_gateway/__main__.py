"""CLI entrypoint."""

from agentready_gateway.app import create_app


def main() -> None:
    import uvicorn

    uvicorn.run(
        "agentready_gateway.app:create_app",
        factory=True,
        host="0.0.0.0",
        port=8080,
        reload=False,
    )


if __name__ == "__main__":
    main()
