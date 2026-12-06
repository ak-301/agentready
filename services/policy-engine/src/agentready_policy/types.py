"""Shared policy decision enum for the policy package (mirrors AAS / gateway)."""

from __future__ import annotations

from enum import Enum


class PolicyDecision(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REQUIRES_APPROVAL = "REQUIRES_APPROVAL"
