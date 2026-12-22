import importlib.metadata
import tomllib
from pathlib import Path

import pytest

import lokstep_runtime
from lokstep_runtime import cli

PYPROJECT = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text("utf-8"))


def test_version_matches_pyproject():
    assert lokstep_runtime.__version__ == PYPROJECT["project"]["version"]


def test_runtime_dependencies_are_cryptography_and_httpx_only():
    names = {
        dep.split(">")[0].split("=")[0].split("<")[0]
        for dep in PYPROJECT["project"]["dependencies"]
    }
    assert names == {"cryptography", "httpx"}


def test_entry_points_are_declared():
    assert PYPROJECT["project"]["scripts"] == {"lokstep-runtime": "lokstep_runtime.cli:main"}
    plugins = PYPROJECT["project"]["entry-points"]["pytest11"]
    assert plugins == {"lokstep_runtime": "lokstep_runtime.pytest_plugin"}
    installed = importlib.metadata.entry_points(group="pytest11", name="lokstep_runtime")
    assert [ep.value for ep in installed] == ["lokstep_runtime.pytest_plugin"]


def test_cli_version(capsys):
    with pytest.raises(SystemExit) as info:
        cli.main(["--version"])
    assert info.value.code == 0
    assert lokstep_runtime.__version__ in capsys.readouterr().out


def test_cli_without_subcommand_is_a_config_error():
    assert cli.main([]) == 4
