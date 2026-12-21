"""``lokstep.toml`` (design §8.3): which files of the image are protected."""

from __future__ import annotations

import tomllib
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = [
    "DEFAULT_EXCLUDE",
    "DEFAULT_INCLUDE",
    "DEFAULT_ROOT",
    "MANIFEST_EXCLUDES",
    "SITE_PACKAGES_PREFIX",
    "SITE_PACKAGES_RUNTIME_GLOB",
    "SITE_PACKAGES_TREE_GLOB",
    "IntegrityConfig",
    "effective_globs",
    "load_config",
    "resolve_purelib",
]

DEFAULT_ROOT = "/app"
DEFAULT_INCLUDE = ("**/*",)
DEFAULT_EXCLUDE = (
    "media/**",
    "staticfiles/**",
    "runtime/**",
    "logs/**",
    "**/__pycache__/**",
    "**/*.pyc",
    ".env*",
)
# The four signed files themselves are never protected (they cannot contain their own hash).
MANIFEST_EXCLUDES = (
    "lokstep/checksums.json",
    "lokstep/checksums.json.sig",
    "lokstep/runtime-manifest.json",
    "lokstep/runtime-manifest.json.sig",
)
SITE_PACKAGES_PREFIX = "@site-packages/"
SITE_PACKAGES_TREE_GLOB = SITE_PACKAGES_PREFIX + "**"
SITE_PACKAGES_RUNTIME_GLOB = SITE_PACKAGES_PREFIX + "lokstep_runtime/**"
# Python regenerates bytecode, so the verifier checks sources only.
_SITE_PACKAGES_EXCLUDES = (
    SITE_PACKAGES_PREFIX + "**/__pycache__/**",
    SITE_PACKAGES_PREFIX + "**/*.pyc",
)


@dataclass(frozen=True)
class IntegrityConfig:
    """
    ``include``/``exclude`` are root-relative globs (``MANIFEST_EXCLUDES`` already added to
    ``exclude``). ``purelib`` overrides ``sysconfig.get_paths()["purelib"]`` (tests, odd images).
    """

    app_id: str
    root: Path = Path(DEFAULT_ROOT)
    include: list[str] = field(default_factory=lambda: list(DEFAULT_INCLUDE))
    exclude: list[str] = field(default_factory=lambda: [*DEFAULT_EXCLUDE, *MANIFEST_EXCLUDES])
    protect_site_packages: bool = True
    purelib: Path | None = None


def _invalid(path: object, detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.BUILD_IDENTITY_INVALID, f"{path}: {detail}")


def _glob_list(table: dict, key: str, default: tuple[str, ...], path: object) -> list[str]:
    if key not in table:
        return list(default)
    value = table[key]
    if not isinstance(value, list) or not all(isinstance(item, str) and item for item in value):
        raise _invalid(path, f"[integrity] {key} must be a list of non-empty strings")
    return list(value)


def load_config(path: Path) -> IntegrityConfig:
    """Read ``lokstep.toml``. Any problem is ``BUILD_IDENTITY_INVALID`` (exit 4)."""
    try:
        raw = Path(path).read_bytes()
    except OSError as error:
        raise _invalid(path, f"cannot be read ({error.strerror or error})") from None
    try:
        document = tomllib.loads(raw.decode("utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as error:
        raise _invalid(path, f"is not valid TOML ({error})") from None

    lokstep = document.get("lokstep", {})
    integrity = document.get("integrity", {})
    if not isinstance(lokstep, dict) or not isinstance(integrity, dict):
        raise _invalid(path, "[lokstep] and [integrity] must be tables")

    app_id = lokstep.get("app_id")
    try:
        if not isinstance(app_id, str):
            raise ValueError
        app_id = str(uuid.UUID(app_id))
    except ValueError:
        raise _invalid(path, f"[lokstep] app_id must be a UUID, got {safe_repr(app_id)}") from None

    root = lokstep.get("root", DEFAULT_ROOT)
    if not isinstance(root, str) or not root.startswith("/"):
        raise _invalid(path, f"[lokstep] root must be an absolute path, got {safe_repr(root)}")

    protect = integrity.get("protect_site_packages", True)
    if not isinstance(protect, bool):
        raise _invalid(path, "[integrity] protect_site_packages must be true or false")

    include = _glob_list(integrity, "include", DEFAULT_INCLUDE, path)
    exclude = _glob_list(integrity, "exclude", DEFAULT_EXCLUDE, path)
    exclude += [glob for glob in MANIFEST_EXCLUDES if glob not in exclude]
    return IntegrityConfig(
        app_id=app_id,
        root=Path(root),
        include=include,
        exclude=exclude,
        protect_site_packages=protect,
    )


def resolve_purelib(config: IntegrityConfig) -> Path:
    import sysconfig

    return config.purelib or Path(sysconfig.get_paths()["purelib"])


def _dedupe(items: list[str]) -> list[str]:
    return list(dict.fromkeys(items))


def effective_globs(config: IntegrityConfig) -> tuple[list[str], list[str]]:
    """
    The include/exclude lists CI signs: the config's, the manifest files, and the
    ``@site-packages/`` globs. ``lokstep_runtime`` is covered whatever ``protect_site_packages``.
    """
    site = SITE_PACKAGES_TREE_GLOB if config.protect_site_packages else SITE_PACKAGES_RUNTIME_GLOB
    include = _dedupe([*config.include, site])
    exclude = _dedupe([*config.exclude, *MANIFEST_EXCLUDES, *_SITE_PACKAGES_EXCLUDES])
    return include, exclude
