"""Tests for the application startup behavior."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from unittest import mock

from app.config import get_startup_record


class StartupTests(unittest.TestCase):
    """Verify that the application starts with safe, predictable values."""

    def test_startup_record_uses_safe_defaults(self) -> None:
        """The application should start without local environment settings."""
        with mock.patch.dict(os.environ, {}, clear=True):
            record = get_startup_record()

        self.assertEqual(record["application"], "hcp-targeting-copilot")
        self.assertEqual(record["environment"], "development")
        self.assertEqual(record["status"], "ready")
        self.assertEqual(record["week"], 1)

    def test_documented_command_starts_application(self) -> None:
        """Running the app module should produce valid startup JSON."""
        completed = subprocess.run(
            [sys.executable, "-m", "app"],
            check=True,
            capture_output=True,
            text=True,
        )

        record = json.loads(completed.stdout)

        self.assertEqual(record["status"], "ready")


if __name__ == "__main__":
    unittest.main()