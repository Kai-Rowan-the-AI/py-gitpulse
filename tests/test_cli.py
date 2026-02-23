"""Tests for CLI module."""

import pytest
from click.testing import CliRunner
from gitpulse.cli import main


def test_cli_help():
    """Test CLI help output."""
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "Analyze Git repository activity" in result.output
