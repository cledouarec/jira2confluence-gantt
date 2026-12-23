# Copyright 2026 Christophe Le Douarec
"""Tests for the command line interface."""

import pytest

from jira2confluencegantt.cli import main


def test_main_without_arguments_prints_usage(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Running the CLI without a configuration file prints the usage."""
    monkeypatch.setattr("sys.argv", ["jira2confluence-gantt"])
    main()
    # The program name is derived from how Python was launched, and it
    # differs between platforms and Python versions.
    usage = capsys.readouterr().out
    assert usage.startswith("usage: ")
    assert usage.rstrip().endswith("[-h] [-v] [config.yaml]")


def test_help_flag_exits(monkeypatch: pytest.MonkeyPatch) -> None:
    """The ``--help`` flag prints the help and exits successfully."""
    monkeypatch.setattr("sys.argv", ["jira2confluence-gantt", "--help"])
    with pytest.raises(SystemExit) as error:
        main()
    assert error.value.code == 0
