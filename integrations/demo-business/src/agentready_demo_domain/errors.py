"""Domain errors for the demo business system of record."""

from __future__ import annotations


class DomainError(Exception):
    def __init__(self, code: str, message: str, http_status: int = 400) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status
