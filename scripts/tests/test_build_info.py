"""Tests for scripts/build_info.py. Run: python -m unittest discover -s scripts/tests"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import build_info  # noqa: E402


def run(*argv: str, env: dict[str, str] | None = None) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    previous = {key: os.environ.get(key) for key in (env or {})}
    os.environ.update(env or {})
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = build_info.main(list(argv))
    finally:
        for key, value in previous.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
    return code, out.getvalue(), err.getvalue()


class BuildInfoTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def write(self, name: str, text: str | bytes) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            path.write_bytes(text)
        else:
            path.write_text(text, encoding="utf-8")
        return path

    def info(self, *argv: str) -> dict:
        code, out, err = run(*argv, "--project-dir", str(self.root))
        self.assertEqual(code, 0, err)
        return json.loads(out)

    def test_javascript_version_and_checksum(self) -> None:
        self.write("package.json", json.dumps({"name": "x", "version": "1.2.3"}))
        data = b"tarball"
        self.write("x-1.2.3.tgz", data)
        info = self.info("--language", "javascript", "--checksum")
        self.assertEqual(info["version_number"], "1.2.3")
        self.assertEqual(info["checksum"], hashlib.sha256(data).hexdigest())
        self.assertEqual(info["artifacts"], ["x-1.2.3.tgz"])

    def test_python_version_and_wheel(self) -> None:
        self.write("pyproject.toml", '[project]\nname = "x"\nversion = "0.4.0"\n')
        self.write("dist/x-0.4.0-py3-none-any.whl", b"wheel")
        self.write("dist/x-0.4.0.tar.gz", b"sdist")
        info = self.info("--language", "python", "--checksum")
        self.assertEqual(info["artifacts"], ["dist/x-0.4.0-py3-none-any.whl"])
        self.assertEqual(info["checksum"], hashlib.sha256(b"wheel").hexdigest())

    def test_python_dynamic_version_is_explained(self) -> None:
        self.write("pyproject.toml", '[project]\nname = "x"\ndynamic = ["version"]\n')
        code, _, err = run("--language", "python", "--project-dir", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("version_override", err)

    def test_java_version_falls_back_to_parent_and_resolves_properties(self) -> None:
        self.write(
            "pom.xml",
            """<project xmlns="http://maven.apache.org/POM/4.0.0">
              <parent><version>${revision}</version></parent>
              <properties><revision>2.0.1</revision></properties>
            </project>""",
        )
        self.assertEqual(self.info("--language", "java")["version_number"], "2.0.1")

    def test_java_skips_sources_and_javadoc_jars(self) -> None:
        self.write("pom.xml", "<project><version>1.0.0</version></project>")
        self.write("target/app-1.0.0.jar", b"jar")
        self.write("target/app-1.0.0-sources.jar", b"src")
        self.write("target/app-1.0.0-javadoc.jar", b"doc")
        info = self.info("--language", "java", "--checksum")
        self.assertEqual(info["artifacts"], ["target/app-1.0.0.jar"])

    def test_java_unresolved_property_is_reported(self) -> None:
        self.write("pom.xml", "<project><version>${missing}</version></project>")
        code, _, err = run("--language", "java", "--project-dir", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("missing", err)

    def test_checksum_needs_exactly_one_artifact(self) -> None:
        self.write("package.json", json.dumps({"version": "1.0.0"}))
        code, _, err = run("--language", "javascript", "--checksum", "--project-dir", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("nothing matches", err)
        self.write("a.tgz", b"a")
        self.write("b.tgz", b"b")
        code, _, err = run("--language", "javascript", "--checksum", "--project-dir", str(self.root))
        self.assertEqual(code, 1)
        self.assertIn("matches 2", err)

    def test_checksum_is_skipped_unless_requested(self) -> None:
        self.write("package.json", json.dumps({"version": "1.0.0"}))
        self.assertEqual(self.info("--language", "javascript")["checksum"], "")

    def test_version_override_and_v_prefix(self) -> None:
        info = self.info("--language", "python", "--version", "v3.1.0", "--strip-v-prefix")
        self.assertEqual(info["version_number"], "3.1.0")

    def test_changelog_section_becomes_release_notes(self) -> None:
        self.write("package.json", json.dumps({"version": "1.1.0"}))
        self.write("CHANGELOG.md", "# Log\n\n## 1.1.0\n\n- Added a thing\n\n## 1.0.0\n\n- First\n")
        info = self.info("--language", "javascript", "--changelog", "CHANGELOG.md")
        self.assertEqual(info["release_notes"], "- Added a thing")

    def test_github_release_links(self) -> None:
        self.write("package.json", json.dumps({"version": "1.0.0"}))
        self.write("my app-1.0.0.tgz", b"x")
        info = self.info(
            "--language", "javascript", "--release-tag", "v1.0.0", "--repository", "org/repo"
        )
        self.assertEqual(info["release_link"], "https://github.com/org/repo/releases/tag/v1.0.0")
        self.assertEqual(
            info["download_links"],
            ["https://github.com/org/repo/releases/download/v1.0.0/my%20app-1.0.0.tgz"],
        )

    def test_explicit_release_link_wins(self) -> None:
        self.write("package.json", json.dumps({"version": "1.0.0"}))
        info = self.info(
            "--language", "javascript", "--release-tag", "v1", "--repository", "o/r",
            "--release-link", "https://example.com/r",
        )
        self.assertEqual(info["release_link"], "https://example.com/r")

    def test_github_output_handles_multiline_values(self) -> None:
        self.write("package.json", json.dumps({"version": "1.0.0"}))
        self.write("CHANGELOG.md", "## 1.0.0\n\nline one\nline two\n")
        output = self.root / "github_output"
        code, _, err = run(
            "--language", "javascript", "--changelog", "CHANGELOG.md", "--github-output",
            "--project-dir", str(self.root), env={"GITHUB_OUTPUT": str(output)},
        )
        self.assertEqual(code, 0, err)
        text = output.read_text(encoding="utf-8")
        self.assertIn("version_number=1.0.0\n", text)
        self.assertIn("download_links=[]\n", text)
        self.assertRegex(text, r"release_notes<<EOF_[0-9a-f]+\nline one\nline two\nEOF_[0-9a-f]+\n")


if __name__ == "__main__":
    unittest.main()
