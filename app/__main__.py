"""Command-line entry point for the application."""

from __future__ import annotations

import json

from app.config import get_startup_record


def main() -> None:
    """Start the application and print its status."""
    print(json.dumps(get_startup_record(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()