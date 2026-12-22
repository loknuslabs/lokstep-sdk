"""The generated Java client takes its version from the parent pom. Run: python -m unittest discover -s scripts/tests"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import generate_all  # noqa: E402


class GeneratedJavaVersionTest(unittest.TestCase):
    def test_generator_config_does_not_pin_the_artifact_version(self) -> None:
        # A version here goes stale on every release bump and makes `generate_all.py --check` fail.
        self.assertNotIn("artifactVersion", generate_all.JAVA_CONFIG.read_text(encoding="utf-8"))

    def test_generator_is_given_the_parent_pom_version(self) -> None:
        commands: list[list[str]] = []
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(generate_all, "run", commands.append):
            generate_all.generate_java(Path("generator.jar"), Path("openapi.json"), Path(tmp) / "lokstep-api")
        self.assertEqual(len(commands), 1)
        command = commands[0]
        index = command.index("--additional-properties")
        self.assertEqual(command[index + 1], f"artifactVersion={generate_all.java_parent_version()}")


if __name__ == "__main__":
    unittest.main()
