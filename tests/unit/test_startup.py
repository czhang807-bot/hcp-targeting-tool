"""Tests for the application startup command."""

from app.__main__ import main


def test_startup_message(capsys) -> None:
    """The application should display its name and startup status."""
    main()

    output = capsys.readouterr().out

    assert "HCP Opportunity & Targeting Copilot" in output
    assert "Status: Week 1 setup complete" in output