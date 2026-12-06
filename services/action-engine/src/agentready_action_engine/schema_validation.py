"""Input/output schema validation against registry JSON Schemas."""

from __future__ import annotations

from typing import Any

from agentready_action_engine.types import EngineDenial

try:
    import jsonschema
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    jsonschema = None  # type: ignore
    Draft202012Validator = None  # type: ignore


def validate_against_schema(
    instance: dict[str, Any],
    schema: dict[str, Any],
    *,
    which: str,
) -> EngineDenial | None:
    if not schema:
        return None
    if jsonschema is None:
        return EngineDenial(
            code="COMPONENT_NOT_IMPLEMENTED",
            message="jsonschema dependency missing",
            http_status=501,
            details={"component": "action_engine"},
        )
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    if not errors:
        return None
    first = errors[0]
    return EngineDenial(
        code="INPUT_VALIDATION_FAILED" if which == "input" else "OUTPUT_VALIDATION_FAILED",
        message=first.message,
        http_status=400 if which == "input" else 500,
        details={
            "component": "action_engine",
            "path": list(first.path),
            "which": which,
        },
    )
