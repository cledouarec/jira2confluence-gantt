# Copyright 2021 Christophe Le Douarec
"""Unit tests for config."""

import json
from pathlib import Path

import pytest
from pydantic import SecretStr

from jira2confluencegantt.config import GlobalConfig, load_global_config

pytestmark = pytest.mark.usefixtures("_secrets")


@pytest.fixture
def _secrets(monkeypatch: pytest.MonkeyPatch) -> None:
    """Set secrets as environment variables."""
    monkeypatch.setenv("ATLASSIAN_USER", "Username")
    monkeypatch.setenv("ATLASSIAN_TOKEN", "Token")


@pytest.fixture(scope="module")
def script_loc(request: pytest.FixtureRequest) -> Path:
    """Return the directory of the currently running test script."""
    return request.path.parent


def test_load_config_with_invalid_file_extension() -> None:
    """Loads config with unsupported file extension.

    It must raise an exception.
    """
    with pytest.raises(
        ValueError,
        match="Unknown file extension for configuration",
    ):
        load_global_config("config.test")


def test_yaml_basic_config(script_loc: Path) -> None:
    """Test YAML basic config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/basic_config.yaml")
    load_global_config(config)


def test_json_basic_config(script_loc: Path) -> None:
    """Test JSON basic config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/basic_config.json")
    load_global_config(config)


def test_yaml_basic_with_dependency_links_config(script_loc: Path) -> None:
    """Test YAML basic config with dependency links.

    It must be loaded without errors.
    """
    config = str(
        script_loc / "../examples/basic_with_dependency_link_config.yaml",
    )
    load_global_config(config)


def test_json_basic_with_dependency_links_config(script_loc: Path) -> None:
    """Test JSON basic config with dependency links.

    It must be loaded without errors.
    """
    config = str(
        script_loc / "../examples/basic_with_dependency_link_config.json",
    )
    load_global_config(config)


def test_yaml_full_config(script_loc: Path) -> None:
    """Test YAML full config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/full_config.yaml")
    load_global_config(config)


def test_json_full_config(script_loc: Path) -> None:
    """Test JSON full config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/full_config.json")
    load_global_config(config)


def test_yaml_multi_projects_config(script_loc: Path) -> None:
    """Test YAML multi projects' config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/multi_projects_config.yaml")
    load_global_config(config)


def test_json_multi_projects_config(script_loc: Path) -> None:
    """Test JSON multi projects' config.

    It must be loaded without errors.
    """
    config = str(script_loc / "../examples/multi_projects_config.json")
    load_global_config(config)


def test_yaml_multi_projects_with_anchor_config(script_loc: Path) -> None:
    """Test YAML multi projects config with anchor.

    It must be loaded without errors.
    """
    config = str(
        script_loc / "../examples/multi_projects_with_anchor_config.yaml",
    )
    load_global_config(config)


def test_config_with_empty_config() -> None:
    """Test Empty config.

    It must raise an exception.
    """
    with pytest.raises(
        TypeError,
        match="missing 1 required positional argument",
    ):
        GlobalConfig({})


def test_global_config_json(
    script_loc: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test the JSON serialization of the global configuration.

    It must be valid JSON containing the secrets and the configuration,
    with the token masked.
    """
    monkeypatch.setenv("ATLASSIAN_TOKEN", "DoNotLeakThisToken")
    config = str(script_loc / "../examples/basic_config.yaml")
    output = load_global_config(config).json()

    document = json.loads(output)
    assert document["secrets"]["user"] == "Username"
    assert document["secrets"]["token"] == str(SecretStr("Token"))
    assert document["config"]["server"]["jira"] == (
        "https://my.jira.server.com/"
    )
    assert document["config"]["projects"][0]["name"] == "Project name"
    assert "DoNotLeakThisToken" not in output
