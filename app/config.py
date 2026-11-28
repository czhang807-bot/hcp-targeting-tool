"""Application configuration and startup metadata."""

from __future__ import annotations

import os


def get_startup_record() -> dict[str, str | int]:
    """Return non-sensitive information confirming that the app can start."""
    return {
        "application": "hcp-targeting-copilot",
        "environment": os.getenv("APP_ENV", "development"),
        "status": "ready",
        "week": 1,
    }