#!/usr/bin/env python3
"""Create the ``ci-vX.Y.Z`` tag of the build workflows and move ``ci-vX`` to it.

The version is the ``actions_ref`` default in ``lokstep-docker-build.yml``. CI runs this on ``main``
after every check has passed. It does nothing when the tag already belongs to an earlier commit, so a
release happens only when that default is raised, and a ``ci-vX`` that someone moved back stays there.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ".github/workflows/lokstep-docker-build.yml"
# What a ci-v tag releases.
RELEASED = (".github/workflows/lokstep-*.yml", ".github/actions")
VERSION = re.compile(r"ci-v(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], cwd=ROOT, check=False, capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or f"git {args[0]} failed")
    return result.stdout.strip()


def parse(tag: str) -> tuple[int, ...] | None:
    match = VERSION.fullmatch(tag)
    return tuple(int(part) for part in match.groups()) if match else None


def workflow_tag() -> str:
    text = (ROOT / WORKFLOW).read_text(encoding="utf-8")
    found = re.findall(r"^\s+default:\s*[\"']?(ci-v\S+?)[\"']?\s*$", text, re.MULTILINE)
    if len(found) != 1 or parse(found[0]) is None:
        raise SystemExit(f"{WORKFLOW} must have exactly one ci-vX.Y.Z default, found {found}")
    return found[0]


def remote_tags() -> dict[str, str]:
    """Every ci-v tag on origin with its commit."""
    tags: dict[str, str] = {}
    for line in git("ls-remote", "--tags", "origin", "ci-v*").splitlines():
        commit, ref = line.split("\t")
        name = ref.removeprefix("refs/tags/")
        # An annotated tag has a second line, ending in ^{}, with the commit it points at.
        if name.endswith("^{}") or name not in tags:
            tags[name.removesuffix("^{}")] = commit
    return tags


def main() -> None:
    parser = argparse.ArgumentParser(description="Tag the build workflows with the version they name.")
    parser.add_argument("--push", action="store_true", help="Create the tags. Without it, only say what would happen.")
    args = parser.parse_args()

    tag = workflow_tag()
    version = parse(tag)
    assert version is not None
    head = git("rev-parse", "HEAD")
    tags = remote_tags()

    if tag in tags and tags[tag] != head:
        print(f"{tag} is already released. Nothing to do.")
        if git("diff", "--name-only", tags[tag], head, "--", *RELEASED):
            print(
                f"::warning title=Build workflows changed without a release::They differ from {tag}. "
                "Raise the ci-v version (docs/enforced-builds.md) to release the change."
            )
        return

    major = f"ci-v{version[0]}"
    released = [found for found in map(parse, tags) if found and found[0] == version[0]]
    pushes = []
    if tag not in tags:
        pushes.append((f"{head}:refs/tags/{tag}", []))
    # A fix for an older minor version must not take the major tag back.
    if version == max([version, *released]) and tags.get(major) != head:
        lease = f"--force-with-lease=refs/tags/{major}:{tags.get(major, '')}"
        pushes.append((f"{head}:refs/tags/{major}", [lease]))
    for refspec, options in pushes:
        if args.push:
            git("push", *options, "origin", refspec)
        print(f"{'Pushed' if args.push else 'Would push'} {refspec}")
    if not pushes:
        print(f"{tag} and {major} are already on this commit.")


if __name__ == "__main__":
    main()
