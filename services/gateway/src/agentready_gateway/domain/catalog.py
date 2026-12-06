"""Legacy static catalog — superseded by Capability Registry (Stage 7).

Kept as a thin re-export of known MVP action names for tests that only need names.
Resolution at runtime goes through agentready_registry.
"""

from __future__ import annotations

from agentready_gateway.domain.types import AccessLevel, ActionDescriptor

# Informative snapshot of AAS MVP action names (not used for live resolution).
_MVP_ACTIONS: tuple[ActionDescriptor, ...] = (
    ActionDescriptor("get_discovery", "discovery", AccessLevel.DISCOVER_RECOMMEND, False),
    ActionDescriptor("list_capabilities", "discovery", AccessLevel.DISCOVER_RECOMMEND, False),
    ActionDescriptor("list_services", "services", AccessLevel.DISCOVER_RECOMMEND, False),
    ActionDescriptor("search_services", "services", AccessLevel.DISCOVER_RECOMMEND, False),
    ActionDescriptor("get_service", "services", AccessLevel.READ, False),
    ActionDescriptor("check_availability", "availability", AccessLevel.DISCOVER_RECOMMEND, False),
    ActionDescriptor("prepare_booking", "booking", AccessLevel.REQUEST_PREPARE, False),
    ActionDescriptor("book_appointment", "booking", AccessLevel.EXECUTE, True),
)

ACTION_CATALOG: dict[str, ActionDescriptor] = {a.name: a for a in _MVP_ACTIONS}


def resolve_action(action_name: str) -> ActionDescriptor | None:
    """Deprecated for gateway resolution — use Capability Registry."""
    return ACTION_CATALOG.get(action_name)


def known_action_names() -> frozenset[str]:
    return frozenset(ACTION_CATALOG.keys())
