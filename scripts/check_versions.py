#!/usr/bin/env python3
"""Check each SDK version, its changelog entry, and its release tag.

Tags are ``js-vX.Y.Z``, ``python-vX.Y.Z``, ``java-vX.Y.Z``, ``runtime-vX.Y.Z``
(the ``lokstep-runtime`` package in ``packages/python-runtime``), and
``portal-vX.Y.Z`` (the React customer portal in ``packages/portal``). CI and the
publish workflow pass ``--require-untagged`` so a package version cannot match
a tag that already exists. A tag push checks ``--tag-ref`` instead, because
that tag is supposed to match the package version.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)
SDKS = ("typescript", "python", "java", "runtime", "portal")
TAG_PREFIX = {
    "typescript": "js",
    "python": "python",
    "java": "java",
    "runtime": "runtime",
    "portal": "portal",
}
PACKAGE_FOLDER = {
    "typescript": "javascript",
    "python": "python",
    "java": "java",
    "runtime": "python-runtime",
    "portal": "portal",
}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def child_text(element: ET.Element, name: str) -> str | None:
    for child in element:
        if local_name(child.tag) == name and child.text:
            return child.text.strip()
    return None


def parse_pom(path: Path) -> ET.Element:
    return ET.parse(path).getroot()


def parent_version(root: ET.Element) -> str | None:
    for child in root:
        if local_name(child.tag) == "parent":
            return child_text(child, "version")
    return None


def dependency_version(root: ET.Element, group_id: str, artifact_id: str) -> str | None:
    for element in root.iter():
        if local_name(element.tag) != "dependency":
            continue
        if child_text(element, "groupId") == group_id and child_text(element, "artifactId") == artifact_id:
            return child_text(element, "version")
    return None


def read_versions() -> dict[str, str]:
    package = json.loads((ROOT / "packages" / "javascript" / "package.json").read_text(encoding="utf-8"))
    portal = json.loads((ROOT / "packages" / "portal" / "package.json").read_text(encoding="utf-8"))
    python_project = tomllib.loads((ROOT / "packages" / "python" / "pyproject.toml").read_text(encoding="utf-8"))
    runtime_project = tomllib.loads(
        (ROOT / "packages" / "python-runtime" / "pyproject.toml").read_text(encoding="utf-8")
    )
    java_parent = parse_pom(ROOT / "packages" / "java" / "pom.xml")
    java_module = parse_pom(ROOT / "packages" / "java" / "lokstep" / "pom.xml")
    java_api = parse_pom(ROOT / "packages" / "java" / "lokstep-api" / "pom.xml")
    java_values = {
        "packages/java/pom.xml": child_text(java_parent, "version"),
        "packages/java/lokstep/pom.xml parent": parent_version(java_module),
        "packages/java/lokstep/pom.xml lokstep-sdk-java-api": dependency_version(java_module, "io.loknuslabs", "lokstep-sdk-java-api"),
        "packages/java/lokstep-api/pom.xml parent": parent_version(java_api),
        "packages/java/lokstep-api/pom.xml": child_text(java_api, "version"),
    }
    missing = [name for name, version in java_values.items() if not version]
    if missing:
        raise SystemExit(f"Java version is missing from: {', '.join(missing)}")
    unique = set(java_values.values())
    if len(unique) != 1:
        details = ", ".join(f"{name}={version}" for name, version in java_values.items())
        raise SystemExit(f"Java module versions disagree: {details}")
    return {
        "typescript": package["version"],
        "python": python_project["project"]["version"],
        "java": next(iter(unique)),
        "runtime": runtime_project["project"]["version"],
        "portal": portal["version"],
    }


def changelog_path(sdk: str) -> Path:
    return ROOT / "packages" / PACKAGE_FOLDER[sdk] / "CHANGELOG.md"


def require_semver(sdk: str, version: str) -> None:
    if SEMVER.fullmatch(version) is None:
        raise SystemExit(f"{sdk} version {version!r} is not a semantic version")


def require_changelog(sdk: str, version: str) -> None:
    text = changelog_path(sdk).read_text(encoding="utf-8")
    if re.search(rf"^## {re.escape(version)}\s*$", text, re.MULTILINE) is None:
        raise SystemExit(f"{changelog_path(sdk).relative_to(ROOT)} has no heading for {version}")


def release_tag(sdk: str, version: str) -> str:
    return f"{TAG_PREFIX[sdk]}-v{version}"


def git_tags() -> set[str]:
    result = subprocess.run(
        ["git", "tag", "--list"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise SystemExit(result.stderr.strip() or "git tag --list failed")
    return {line.strip() for line in result.stdout.splitlines() if line.strip()}


def selected(sdk: str, name: str) -> bool:
    return sdk in {"all", name}


def main() -> None:
    parser = argparse.ArgumentParser(description="Check LokSTEP SDK versions and release tags.")
    parser.add_argument("--sdk", choices=("all", *SDKS), default="all")
    parser.add_argument(
        "--require-untagged",
        action="store_true",
        help="Fail when the release tag for the selected SDK version already exists.",
    )
    parser.add_argument(
        "--tag-ref",
        default="",
        help="Tag name to compare with the SDK version, such as js-v0.1.0 or runtime-v0.1.0.",
    )
    parser.add_argument(
        "--print-tag",
        action="store_true",
        help="Print the release tag after the checks pass. Requires one SDK.",
    )
    args = parser.parse_args()
    if args.print_tag and args.sdk == "all":
        raise SystemExit("--print-tag requires one SDK")

    versions = read_versions()
    for sdk in SDKS:
        if not selected(args.sdk, sdk):
            continue
        require_semver(sdk, versions[sdk])
        require_changelog(sdk, versions[sdk])

    if args.require_untagged:
        existing = git_tags()
        for sdk in SDKS:
            if not selected(args.sdk, sdk):
                continue
            tag = release_tag(sdk, versions[sdk])
            if tag in existing:
                raise SystemExit(f"{tag} already exists. Bump the {sdk} version.")

    if args.tag_ref:
        matched = False
        for sdk in SDKS:
            prefix = f"{TAG_PREFIX[sdk]}-v"
            if not args.tag_ref.startswith(prefix):
                continue
            matched = True
            expected = release_tag(sdk, versions[sdk])
            if args.tag_ref != expected:
                raise SystemExit(
                    f"Tag {args.tag_ref} does not match {sdk} version {versions[sdk]} ({expected})"
                )
        if not matched:
            raise SystemExit(f"Tag {args.tag_ref} is not an SDK release tag")

    if args.print_tag:
        print(release_tag(args.sdk, versions[args.sdk]))
        return
    for sdk in SDKS:
        if selected(args.sdk, sdk):
            print(f"{sdk} {versions[sdk]} tag {release_tag(sdk, versions[sdk])}")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
