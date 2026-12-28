"""Tests for scripts/check_versions.py. Run: python -m unittest discover -s scripts/tests"""

from __future__ import annotations

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_versions  # noqa: E402

VERSIONS = {"typescript": "1.2.0", "python": "2.0.1", "java": "3.1.4", "runtime": "0.9.0", "portal": "0.4.0"}

POM = """<project xmlns="http://maven.apache.org/POM/4.0.0">
  {parent}
  <groupId>io.loknuslabs</groupId>
  <artifactId>{artifact}</artifactId>
  <version>{version}</version>
  {dependencies}
</project>
"""
PARENT = "<parent><groupId>io.loknuslabs</groupId><artifactId>lokstep-sdk-java-parent</artifactId><version>{}</version></parent>"
API_DEPENDENCY = (
    "<dependencies><dependency><groupId>io.loknuslabs</groupId>"
    "<artifactId>lokstep-sdk-java-api</artifactId><version>{}</version></dependency></dependencies>"
)


def git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


class CheckVersionsTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.write_tree(VERSIONS)
        git(self.root, "init", "-q")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "init")
        patcher = mock.patch.object(check_versions, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def write(self, relative: str, text: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def write_tree(self, versions: dict[str, str], java_api_dependency: str | None = None) -> None:
        java = versions["java"]
        self.write("packages/javascript/package.json", json.dumps({"version": versions["typescript"]}))
        self.write("packages/portal/package.json", json.dumps({"version": versions["portal"]}))
        self.write("packages/python/pyproject.toml", f'[project]\nversion = "{versions["python"]}"\n')
        self.write("packages/python-runtime/pyproject.toml", f'[project]\nversion = "{versions["runtime"]}"\n')
        self.write(
            "packages/java/pom.xml",
            POM.format(parent="", artifact="lokstep-sdk-java-parent", version=java, dependencies=""),
        )
        self.write(
            "packages/java/lokstep/pom.xml",
            POM.format(
                parent=PARENT.format(java),
                artifact="lokstep-sdk-java",
                version=java,
                dependencies=API_DEPENDENCY.format(java_api_dependency or java),
            ),
        )
        self.write(
            "packages/java/lokstep-api/pom.xml",
            POM.format(parent=PARENT.format(java), artifact="lokstep-sdk-java-api", version=java, dependencies=""),
        )
        for sdk, folder in check_versions.PACKAGE_FOLDER.items():
            self.write(f"packages/{folder}/CHANGELOG.md", f"# Changelog\n\n## {versions[sdk]}\n\n- Change.\n")

    def run_check(self, *argv: str) -> tuple[str | None, str]:
        """Run main() with argv; return (SystemExit message or None, stdout)."""
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["check_versions.py", *argv]), contextlib.redirect_stdout(out):
            try:
                check_versions.main()
            except SystemExit as stop:
                return str(stop.code), out.getvalue()
        return None, out.getvalue()

    def test_untagged_versions_pass_and_print_each_tag(self) -> None:
        git(self.root, "tag", "js-v1.1.0")
        error, out = self.run_check("--require-untagged")
        self.assertIsNone(error)
        self.assertIn("typescript 1.2.0 tag js-v1.2.0", out)
        self.assertIn("python 2.0.1 tag python-v2.0.1", out)
        self.assertIn("java 3.1.4 tag java-v3.1.4", out)
        self.assertIn("runtime 0.9.0 tag runtime-v0.9.0", out)
        self.assertIn("portal 0.4.0 tag portal-v0.4.0", out)

    def test_a_tagged_version_fails_and_names_the_sdk(self) -> None:
        tags = (
            ("typescript", "js-v1.2.0"),
            ("java", "java-v3.1.4"),
            ("runtime", "runtime-v0.9.0"),
            ("portal", "portal-v0.4.0"),
        )
        for sdk, tag in tags:
            with self.subTest(sdk=sdk):
                git(self.root, "tag", tag)
                error, _ = self.run_check("--require-untagged")
                self.assertEqual(error, f"{tag} already exists. Bump the {sdk} version.")
                git(self.root, "tag", "-d", tag)

    def test_tags_are_ignored_without_require_untagged(self) -> None:
        git(self.root, "tag", "python-v2.0.1")
        error, _ = self.run_check()
        self.assertIsNone(error)

    def test_sdk_option_checks_only_that_sdk(self) -> None:
        git(self.root, "tag", "js-v1.2.0")
        error, out = self.run_check("--sdk", "python", "--require-untagged")
        self.assertIsNone(error)
        self.assertEqual(out.strip(), "python 2.0.1 tag python-v2.0.1")
        error, _ = self.run_check("--sdk", "typescript", "--require-untagged")
        self.assertEqual(error, "js-v1.2.0 already exists. Bump the typescript version.")

    def test_missing_changelog_heading_fails(self) -> None:
        self.write("packages/python/CHANGELOG.md", "# Changelog\n\n## 2.0.0\n")
        error, _ = self.run_check()
        self.assertEqual(error, "packages/python/CHANGELOG.md has no heading for 2.0.1")

    def test_non_semver_version_fails(self) -> None:
        self.write_tree({**VERSIONS, "runtime": "0.9"})
        error, _ = self.run_check()
        self.assertEqual(error, "runtime version '0.9' is not a semantic version")

    def test_java_module_versions_must_agree(self) -> None:
        self.write_tree(VERSIONS, java_api_dependency="3.1.3")
        error, _ = self.run_check()
        self.assertIn("Java module versions disagree", error or "")
        self.assertIn("lokstep-sdk-java-api=3.1.3", error or "")

    def test_tag_ref_must_match_the_sdk_version(self) -> None:
        self.assertIsNone(self.run_check("--tag-ref", "java-v3.1.4")[0])
        self.assertEqual(
            self.run_check("--tag-ref", "java-v3.1.3")[0],
            "Tag java-v3.1.3 does not match java version 3.1.4 (java-v3.1.4)",
        )
        self.assertEqual(self.run_check("--tag-ref", "ci-v1.0.0")[0], "Tag ci-v1.0.0 is not an SDK release tag")

    def test_print_tag_needs_one_sdk(self) -> None:
        self.assertEqual(self.run_check("--print-tag")[0], "--print-tag requires one SDK")
        error, out = self.run_check("--sdk", "runtime", "--print-tag")
        self.assertIsNone(error)
        self.assertEqual(out.strip(), "runtime-v0.9.0")


class RepositoryVersionsTest(unittest.TestCase):
    """The real packages: versions agree, are semantic, and each has a changelog heading."""

    def test_repository_versions_are_consistent(self) -> None:
        versions = check_versions.read_versions()
        self.assertEqual(set(versions), set(check_versions.SDKS))
        for sdk, version in versions.items():
            with self.subTest(sdk=sdk):
                check_versions.require_semver(sdk, version)
                check_versions.require_changelog(sdk, version)

    def test_copies_of_each_version_match_the_package_version(self) -> None:
        """check_versions reads the package files; these copies must be bumped with them."""
        versions = check_versions.read_versions()
        root = check_versions.ROOT
        copies = {
            "typescript": [
                ("packages/javascript/src/version.ts", r'SDK_VERSION = "([^"]+)"'),
            ],
            "python": [
                ("packages/python/src/lokstep/__init__.py", r'__version__ = "([^"]+)"'),
                ("packages/python/src/lokstep/logging.py", r'SDK_VERSION = "([^"]+)"'),
            ],
            "java": [
                (
                    "packages/java/lokstep-api/src/main/java/io/loknuslabs/lokstep/generated/client/Configuration.java",
                    r'VERSION = "([^"]+)"',
                ),
                ("packages/java/lokstep-api/build.gradle", r"version = '([^']+)'"),
                ("packages/java/lokstep-api/build.sbt", r'version := "([^"]+)"'),
                (
                    "packages/java/lokstep/src/main/java/io/loknuslabs/lokstep/core/LokSTEPInterceptor.java",
                    r'USER_AGENT = "lokstep-sdk-java/([^"]+)"',
                ),
            ],
            "runtime": [
                ("packages/python-runtime/src/lokstep_runtime/__init__.py", r'__version__ = "([^"]+)"'),
            ],
        }
        for sdk, files in copies.items():
            for relative, pattern in files:
                with self.subTest(sdk=sdk, file=relative):
                    match = re.search(pattern, (root / relative).read_text(encoding="utf-8"))
                    self.assertIsNotNone(match, f"{relative}: no version found")
                    self.assertEqual(match.group(1), versions[sdk], relative)


if __name__ == "__main__":
    unittest.main()
