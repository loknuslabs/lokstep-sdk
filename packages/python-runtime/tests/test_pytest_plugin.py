"""The pytest plugin (Task 16, design D11 and §10).

Each case runs a separate pytest (or plain Python) process, so the plugin is loaded the way an
app's test suite loads it: through the ``pytest11`` entry point. This suite itself runs with the
plugin disabled (``-p no:lokstep_runtime`` in ``pyproject.toml``) so the orchestrator is tested
for real.
"""

from __future__ import annotations

import os
import subprocess
import sys
import textwrap
from pathlib import Path

INNER_TEST = textwrap.dedent(
    """
    import os
    import sys

    from lokstep_runtime import _testing
    from lokstep_runtime.startup import RuntimeConfig, is_validated, validate

    class ExplodingStore:
        def get_or_create_installation_id(self):
            raise AssertionError("store used")

        def load_last_envelope(self):
            raise AssertionError("store used")

        def save_envelope(self, env):
            raise AssertionError("store used")

        def clear_envelope(self):
            raise AssertionError("store used")

    def test_validate_is_a_no_op(tmp_path):
        opened = []
        watched = str(tmp_path)

        def audit(event, args):
            if event in ("open", "os.listdir", "os.scandir") and args and watched in str(args[0]):
                opened.append((event, args[0]))
            if event.startswith("socket."):
                opened.append((event, args))

        sys.addaudithook(audit)
        config = RuntimeConfig(
            manifest_dir=tmp_path / "lokstep",
            config_path=tmp_path / "lokstep.toml",
            store=ExplodingStore(),
            env={"LOKSTEP_LICENSE_KEY": "secret"},
        )
        result = validate(config)
        assert result.ok is True and result.errors == []
        assert result.revalidator is None
        assert opened == []
        assert is_validated() is True

    def test_plugin_state():
        assert os.environ["LOKSTEP_RUNTIME_DISABLED_FOR_TESTS"] == "1"
        assert _testing.ALLOW_KEYRING_OVERRIDE is True
        assert _testing.validation_disabled() is True
    """
)

OUTSIDE_PYTEST = textwrap.dedent(
    """
    import os
    import sys
    import _pytest  # imported, but the plugin was never loaded by pytest

    os.environ["LOKSTEP_RUNTIME_DISABLED_FOR_TESTS"] = "1"
    from lokstep_runtime import _testing
    from lokstep_runtime.startup import RuntimeConfig, validate

    result = validate(RuntimeConfig(
        manifest_dir=sys.argv[1] + "/lokstep",
        config_path=sys.argv[1] + "/lokstep.toml",
        store=None,
        env=dict(os.environ),
    ))
    assert _testing.ALLOW_KEYRING_OVERRIDE is False
    print(result.ok, result.errors[0].code.value)
    """
)


def clean_env() -> dict[str, str]:
    env = {
        name: value
        for name, value in os.environ.items()
        if not name.startswith(("PYTEST_", "LOKSTEP_"))
    }
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def run(args: list[str], cwd: Path, env: dict[str, str] | None = None):
    return subprocess.run(
        [sys.executable, *args],
        cwd=cwd,
        env=env or clean_env(),
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_plugin_is_loaded_through_the_entry_point(tmp_path: Path):
    (tmp_path / "test_inner.py").write_text(INNER_TEST)
    result = run(["-m", "pytest", "-q", "-p", "no:cacheprovider", "test_inner.py"], tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "2 passed" in result.stdout


def test_plugin_loaded_explicitly_with_autoload_off(tmp_path: Path):
    (tmp_path / "test_inner.py").write_text(INNER_TEST)
    env = clean_env()
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    result = run(
        [
            "-m",
            "pytest",
            "-q",
            "-p",
            "no:cacheprovider",
            "-p",
            "lokstep_runtime.pytest_plugin",
            "test_inner.py",
        ],
        tmp_path,
        env,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_without_the_plugin_validation_runs(tmp_path: Path):
    (tmp_path / "test_inner.py").write_text(INNER_TEST)
    result = run(
        [
            "-m",
            "pytest",
            "-q",
            "-p",
            "no:cacheprovider",
            "-p",
            "no:lokstep_runtime",
            "test_inner.py",
        ],
        tmp_path,
    )
    assert result.returncode == 1
    assert "2 failed" in result.stdout


def test_environment_alone_cannot_disable_validation(tmp_path: Path):
    script = tmp_path / "outside.py"
    script.write_text(OUTSIDE_PYTEST)
    env = clean_env()
    env["LOKSTEP_RUNTIME_DISABLED_FOR_TESTS"] = "1"
    result = run([str(script), str(tmp_path)], tmp_path, env)
    assert result.returncode == 0, result.stderr
    assert result.stdout.split() == ["False", "BUILD_IDENTITY_INVALID"]


def test_importing_the_plugin_module_has_no_side_effects(tmp_path: Path):
    code = (
        "import os, lokstep_runtime.pytest_plugin as p\n"
        "from lokstep_runtime import _testing\n"
        "assert 'LOKSTEP_RUNTIME_DISABLED_FOR_TESTS' not in os.environ\n"
        "assert _testing.ALLOW_KEYRING_OVERRIDE is False\n"
        "assert _testing.VALIDATION_DISABLED_FOR_TESTS is False\n"
    )
    result = run(["-c", code], tmp_path)
    assert result.returncode == 0, result.stderr
