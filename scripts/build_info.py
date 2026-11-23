#!/usr/bin/env python3
"""Work out the build information LokSTEP needs from a JavaScript, Python, or Java project.

The reusable ``build-info-*.yml`` workflows call this script. It reads the project's
version, finds the build artifact, hashes it, and (inside GitHub Actions) derives the
release page and download links. It prints one JSON object. With ``--github-output`` it also
writes each field to ``$GITHUB_OUTPUT`` so a later job can pass them to ``publish-build.yml``.

It uses only the standard library, so it runs on any runner with Python 3.11 or newer.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tomllib
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote

LANGUAGES = ("javascript", "python", "java")

# Where each language usually leaves the artifact that users download.
DEFAULT_ARTIFACTS = {
    "javascript": "*.tgz",
    "python": "dist/*.whl",
    "java": "target/*.jar",
}

# Build outputs that are never the artifact people install.
JAVA_EXCLUDED_SUFFIXES = ("-sources.jar", "-javadoc.jar", "-tests.jar", ".original")

PROPERTY_REFERENCE = re.compile(r"\$\{([^}]+)\}")


class BuildInfoError(Exception):
    """A problem the user can fix, reported without a traceback."""


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def child(element: ET.Element, name: str) -> ET.Element | None:
    for node in element:
        if local_name(node.tag) == name:
            return node
    return None


def child_text(element: ET.Element, name: str) -> str | None:
    node = child(element, name)
    if node is not None and node.text and node.text.strip():
        return node.text.strip()
    return None


def javascript_version(project: Path) -> str:
    path = project / "package.json"
    if not path.is_file():
        raise BuildInfoError(f"{path} does not exist")
    version = json.loads(path.read_text(encoding="utf-8")).get("version")
    if not isinstance(version, str) or not version:
        raise BuildInfoError(f"{path} has no \"version\"")
    return version


def python_version(project: Path) -> str:
    path = project / "pyproject.toml"
    if not path.is_file():
        raise BuildInfoError(f"{path} does not exist")
    section = tomllib.loads(path.read_text(encoding="utf-8")).get("project", {})
    version = section.get("version")
    if isinstance(version, str) and version:
        return version
    if "version" in section.get("dynamic", []):
        raise BuildInfoError(
            f"{path} computes its version dynamically. Build the project first and pass the "
            "result as version_override."
        )
    raise BuildInfoError(f"{path} has no [project] version")


def maven_properties(root: ET.Element) -> dict[str, str]:
    properties = child(root, "properties")
    values: dict[str, str] = {}
    if properties is not None:
        for node in properties:
            if node.text and node.text.strip():
                values[local_name(node.tag)] = node.text.strip()
    return values


def java_version(project: Path) -> str:
    pom = project / "pom.xml"
    if pom.is_file():
        root = ET.parse(pom).getroot()
        version = child_text(root, "version")
        if version is None:
            parent = child(root, "parent")
            version = child_text(parent, "version") if parent is not None else None
        if version is None:
            raise BuildInfoError(f"{pom} has no <version> and no parent version")
        properties = maven_properties(root)

        def substitute(match: re.Match[str]) -> str:
            name = match.group(1)
            if name not in properties:
                raise BuildInfoError(
                    f"{pom} uses ${{{name}}} in its version. Pass the resolved value as version_override."
                )
            return properties[name]

        return PROPERTY_REFERENCE.sub(substitute, version)

    gradle = project / "gradle.properties"
    if gradle.is_file():
        for line in gradle.read_text(encoding="utf-8").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() == "version" and value.strip():
                return value.strip()
        raise BuildInfoError(f"{gradle} has no version= line")

    raise BuildInfoError(
        f"No pom.xml or gradle.properties in {project}. Pass the version as version_override."
    )


VERSION_READERS = {
    "javascript": javascript_version,
    "python": python_version,
    "java": java_version,
}


def find_artifacts(project: Path, language: str, pattern: str) -> list[Path]:
    """Return the files under ``project`` that match ``pattern``, sorted."""
    candidates = sorted(path for path in project.glob(pattern) if path.is_file())
    if language == "java":
        candidates = [path for path in candidates if not path.name.endswith(JAVA_EXCLUDED_SUFFIXES)]
    return candidates


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def changelog_section(path: Path, version: str) -> str:
    """Return the body under the ``## <version>`` heading, or an empty string."""
    text = path.read_text(encoding="utf-8")
    heading = re.compile(rf"^##\s+\[?v?{re.escape(version)}\]?(?:\s.*)?$", re.MULTILINE)
    match = heading.search(text)
    if match is None:
        return ""
    rest = text[match.end() :]
    following = re.search(r"^##\s", rest, re.MULTILINE)
    body = rest[: following.start()] if following else rest
    return body.strip()


def github_links(
    repository: str, server_url: str, tag: str, artifact_names: list[str]
) -> tuple[str, list[str]]:
    base = f"{server_url.rstrip('/')}/{repository}/releases"
    release_link = f"{base}/tag/{quote(tag, safe='')}"
    downloads = [f"{base}/download/{quote(tag, safe='')}/{quote(name)}" for name in artifact_names]
    return release_link, downloads


def collect(args: argparse.Namespace) -> dict[str, object]:
    project = Path(args.project_dir).resolve()
    if not project.is_dir():
        raise BuildInfoError(f"{project} is not a directory")

    version = (args.version or "").strip() or VERSION_READERS[args.language](project)
    if args.strip_v_prefix and version.startswith(("v", "V")):
        version = version[1:]

    pattern = args.artifact or DEFAULT_ARTIFACTS[args.language]
    artifacts = find_artifacts(project, args.language, pattern)

    checksum = ""
    if args.checksum:
        if not artifacts:
            raise BuildInfoError(
                f"checksum was requested but nothing matches {pattern!r} in {project}. "
                "Build the project first, or narrow artifact_pattern."
            )
        if len(artifacts) > 1:
            names = ", ".join(path.name for path in artifacts)
            raise BuildInfoError(
                f"checksum needs exactly one file but {pattern!r} matches {len(artifacts)}: {names}. "
                "Narrow artifact_pattern to the one file to hash."
            )
        checksum = sha256_of(artifacts[0])

    release_notes = ""
    if args.changelog:
        changelog = Path(args.changelog)
        if not changelog.is_absolute():
            changelog = project / changelog
        if not changelog.is_file():
            raise BuildInfoError(f"{changelog} does not exist")
        release_notes = changelog_section(changelog, version)

    release_link = args.release_link or ""
    download_links: list[str] = []
    tag = (args.release_tag or "").strip()
    if tag and args.repository:
        derived_link, derived_downloads = github_links(
            args.repository, args.server_url, tag, [path.name for path in artifacts]
        )
        release_link = release_link or derived_link
        download_links = derived_downloads

    return {
        "version_number": version,
        "checksum": checksum,
        "release_link": release_link,
        "download_links": download_links,
        "release_notes": release_notes,
        "artifacts": [str(path.relative_to(project)) for path in artifacts],
    }


def write_github_output(path: Path, info: dict[str, object]) -> None:
    """Append each field to ``$GITHUB_OUTPUT``, using a random delimiter for multi-line values."""
    with path.open("a", encoding="utf-8") as handle:
        for key, value in info.items():
            text = json.dumps(value) if isinstance(value, (list, dict)) else str(value)
            if "\n" in text:
                delimiter = f"EOF_{uuid.uuid4().hex}"
                handle.write(f"{key}<<{delimiter}\n{text}\n{delimiter}\n")
            else:
                handle.write(f"{key}={text}\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--language", choices=LANGUAGES, required=True)
    parser.add_argument("--project-dir", default=".", help="Directory holding package.json, pyproject.toml, or pom.xml.")
    parser.add_argument("--version", default="", help="Use this version instead of reading it from the project.")
    parser.add_argument("--strip-v-prefix", action="store_true", help="Drop a leading v from the version.")
    parser.add_argument("--artifact", default="", help="Glob, relative to the project, for the build artifact.")
    parser.add_argument("--checksum", action="store_true", help="Compute the SHA-256 of the one matching artifact.")
    parser.add_argument("--changelog", default="", help="Changelog whose '## <version>' section becomes the release notes.")
    parser.add_argument("--release-link", default="", help="Release page URL. Derived from the GitHub release when empty.")
    parser.add_argument("--release-tag", default="", help="Git tag of the GitHub release that hosts the artifact.")
    parser.add_argument("--repository", default=os.environ.get("GITHUB_REPOSITORY", ""), help="owner/name of the GitHub repository.")
    parser.add_argument("--server-url", default=os.environ.get("GITHUB_SERVER_URL", "https://github.com"))
    parser.add_argument("--github-output", action="store_true", help="Also write the fields to $GITHUB_OUTPUT.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        info = collect(args)
        if args.github_output:
            target = os.environ.get("GITHUB_OUTPUT")
            if not target:
                raise BuildInfoError("--github-output needs the GITHUB_OUTPUT environment variable")
            write_github_output(Path(target), info)
    except BuildInfoError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
