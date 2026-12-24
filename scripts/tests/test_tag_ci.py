import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import tag_ci  # noqa: E402

REPO = Path(__file__).resolve().parents[2]


def git(cwd: Path, *args: str) -> str:
    identity = ("-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false")
    done = subprocess.run(["git", *identity, *args], cwd=cwd, check=True, capture_output=True, text=True)
    return done.stdout.strip()


class TagCiTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.origin = Path(folder.name) / "origin.git"
        self.root = Path(folder.name) / "clone"
        self.root.mkdir()
        git(self.root, "init", "-q", "--bare", str(self.origin))
        git(self.root, "init", "-q")
        git(self.root, "remote", "add", "origin", str(self.origin))
        patcher = mock.patch.object(tag_ci, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def commit(self, tag: str, extra: str = "") -> str:
        path = self.root / tag_ci.WORKFLOW
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"inputs:\n  actions_ref:\n    default: {tag}\n{extra}", encoding="utf-8")
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "--allow-empty", "-m", tag)
        return git(self.root, "rev-parse", "HEAD")

    def run_it(self, *argv: str) -> str:
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["tag_ci.py", *argv]), contextlib.redirect_stdout(out):
            tag_ci.main()
        return out.getvalue()

    def test_a_raised_version_is_tagged_and_the_major_tag_follows(self) -> None:
        first = self.commit("ci-v1.0.0")
        self.run_it("--push")
        second = self.commit("ci-v1.1.0")
        self.run_it("--push")
        self.assertEqual(tag_ci.remote_tags(), {"ci-v1.0.0": first, "ci-v1.1.0": second, "ci-v1": second})

    def test_without_push_nothing_is_created(self) -> None:
        self.commit("ci-v1.0.0")
        self.assertIn("Would push", self.run_it())
        self.assertEqual(tag_ci.remote_tags(), {})

    def test_a_released_version_is_left_alone(self) -> None:
        first = self.commit("ci-v1.0.0")
        self.run_it("--push")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "docs")
        self.assertNotIn("::warning", self.run_it("--push"))
        self.commit("ci-v1.0.0", "# changed\n")
        self.assertIn("::warning", self.run_it("--push"))
        self.assertEqual(tag_ci.remote_tags(), {"ci-v1.0.0": first, "ci-v1": first})

    def test_a_major_tag_moved_back_by_hand_stays_there(self) -> None:
        first = self.commit("ci-v1.0.0")
        self.run_it("--push")
        self.commit("ci-v1.1.0")
        self.run_it("--push")
        git(self.root, "push", "-q", "--force", "origin", f"{first}:refs/tags/ci-v1")
        git(self.root, "commit", "-q", "--allow-empty", "-m", "docs")
        self.run_it("--push")
        self.assertEqual(tag_ci.remote_tags()["ci-v1"], first)

    def test_a_rerun_finishes_a_half_done_release(self) -> None:
        head = self.commit("ci-v1.0.0")
        git(self.root, "push", "-q", "origin", f"{head}:refs/tags/ci-v1.0.0")
        self.run_it("--push")
        self.assertEqual(tag_ci.remote_tags()["ci-v1"], head)
        self.assertIn("already on this commit", self.run_it("--push"))

    def test_an_older_minor_version_does_not_take_the_major_tag_back(self) -> None:
        newest = self.commit("ci-v1.10.0")
        self.run_it("--push")
        old = self.commit("ci-v1.9.1")
        self.run_it("--push")
        self.assertEqual(tag_ci.remote_tags(), {"ci-v1.10.0": newest, "ci-v1": newest, "ci-v1.9.1": old})

    def test_an_annotated_tag_counts_as_its_commit(self) -> None:
        head = self.commit("ci-v1.0.0")
        git(self.root, "tag", "-a", "ci-v1.0.0", "-m", "release")
        git(self.root, "push", "-q", "origin", "ci-v1.0.0")
        self.assertEqual(tag_ci.remote_tags(), {"ci-v1.0.0": head})

    def test_this_repository_names_one_version(self) -> None:
        with mock.patch.object(tag_ci, "ROOT", REPO):
            self.assertIsNotNone(tag_ci.parse(tag_ci.workflow_tag()))


if __name__ == "__main__":
    unittest.main()
