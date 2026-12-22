"""``lokstep.toml`` (design §8.3): which files of the image are protected."""

from __future__ import annotations

import os
import re
import sysconfig
import tomllib
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.integrity._glob import glob_to_regex_checked, unsafe_exclude_reason
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = [
    "PLATLIB_PREFIX",
    "SITE_PREFIXES",
    "resolve_site_dirs",
    "runtime_closure_globs",
    "DEFAULT_EXCLUDE",
    "DEFAULT_INCLUDE",
    "DEFAULT_PLATLIBDIR",
    "DEFAULT_ROOT",
    "MANIFEST_EXCLUDES",
    "SITE_PACKAGES_PREFIX",
    "IntegrityConfig",
    "effective_globs",
    "load_config",
]

DEFAULT_ROOT = "/app"
DEFAULT_INCLUDE = ("**/*",)
DEFAULT_EXCLUDE = (
    "media/**",
    "staticfiles/**",
    "runtime/**",
    "logs/**",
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
PLATLIB_PREFIX = "@platlib/"
SITE_PREFIXES = (SITE_PACKAGES_PREFIX, PLATLIB_PREFIX)
# Bytecode is protected like any other file (design R24): images precompile, so a .pyc that is
# not in the signed manifest fails closed. Opting out of site-packages protection still covers:
RUNTIME_PACKAGE = "lokstep_runtime"
RUNTIME_DISTRIBUTION = "loknuslabs-lokstep-runtime"
# ``sys.platlibdir`` expected when ``lokstep.toml`` names none (CPython's default).
DEFAULT_PLATLIBDIR = "lib"
STARTUP_HOOK_GLOBS = ("*.pth", "sitecustomize.py", "usercustomize.py")
# Used when distribution metadata is missing; always unioned with what metadata reports.
FALLBACK_CLOSURE = (
    "cryptography",
    "cffi",
    "_cffi_backend*",
    "pycparser",
    "httpx",
    "httpcore",
    "h11",
    "anyio",
    "certifi",
    "idna",
    "sniffio",
)


@dataclass(frozen=True)
class IntegrityConfig:
    """
    ``include``/``exclude`` are root-relative globs (``MANIFEST_EXCLUDES`` already added to
    ``exclude``). ``purelib``/``platlib`` override ``sysconfig.get_paths()`` (tests, odd images).
    """

    app_id: str
    root: Path = Path(DEFAULT_ROOT)
    include: list[str] = field(default_factory=lambda: list(DEFAULT_INCLUDE))
    exclude: list[str] = field(default_factory=lambda: [*DEFAULT_EXCLUDE, *MANIFEST_EXCLUDES])
    protect_site_packages: bool = True
    purelib: Path | None = None
    platlib: Path | None = None
    # ``sys.platlibdir`` of the image's interpreter ("lib", or "lib64" on Fedora-style builds):
    # ``[integrity] platlibdir``. ``lokstep-runtime hash`` refuses unless the hashing interpreter
    # has it, and startup refuses unless the running one does (PYTHONPLATLIBDIR, ruling R53).
    platlibdir: str = DEFAULT_PLATLIBDIR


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

    platlibdir = integrity.get("platlibdir", DEFAULT_PLATLIBDIR)
    if (
        not isinstance(platlibdir, str)
        or not platlibdir
        or "/" in platlibdir
        or "\\" in platlibdir
        or platlibdir in (".", "..")
    ):
        raise _invalid(path, "[integrity] platlibdir must be a directory name such as lib or lib64")

    include = _glob_list(integrity, "include", DEFAULT_INCLUDE, path)
    exclude = _glob_list(integrity, "exclude", DEFAULT_EXCLUDE, path)
    for glob in (*include, *exclude):
        try:
            glob_to_regex_checked(glob)
        except ValueError as error:
            raise _invalid(path, str(error)) from None
    for glob in exclude:
        reason = unsafe_exclude_reason(glob)  # ruling R35
        if reason is not None:
            raise _invalid(path, f"[integrity] {reason}")
    exclude += [glob for glob in MANIFEST_EXCLUDES if glob not in exclude]
    return IntegrityConfig(
        app_id=app_id,
        root=Path(root),
        include=include,
        exclude=exclude,
        protect_site_packages=protect,
        platlibdir=platlibdir,
    )


def resolve_site_dirs(config: IntegrityConfig) -> dict[str, Path]:
    """
    ``{key prefix: directory}``: purelib as ``@site-packages/`` and, when it is a different
    directory, platlib as ``@platlib/`` (compiled extensions on lib64 distros).
    """
    paths = sysconfig.get_paths()
    purelib = config.purelib or Path(paths["purelib"])
    platlib = config.platlib or Path(paths["platlib"])
    dirs = {SITE_PACKAGES_PREFIX: purelib}
    if os.path.realpath(platlib) != os.path.realpath(purelib):
        dirs[PLATLIB_PREFIX] = platlib
    return dirs


def _requirement_name(requirement: str) -> str | None:
    head, _, marker = requirement.partition(";")
    if "extra" in marker:
        return None
    match = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)", head)
    return match.group(1) if match else None


def _top_level_names() -> set[str]:
    """Top-level entries (packages, modules, dist-info dirs) of the runtime's dependency closure."""
    from importlib import metadata

    names: set[str] = set()
    seen: set[str] = set()
    pending = [RUNTIME_DISTRIBUTION]
    while pending:
        name = pending.pop()
        key = re.sub(r"[-_.]+", "-", name).lower()
        if key in seen:
            continue
        seen.add(key)
        try:
            dist = metadata.distribution(name)
        except metadata.PackageNotFoundError:
            continue
        for requirement in dist.requires or ():
            required = _requirement_name(requirement)
            if required:
                pending.append(required)
        for file in dist.files or ():
            first = file.parts[0] if file.parts else ""
            if first and first != ".." and not first.startswith("__editable__"):
                names.add(first)
    return names


def runtime_closure_globs() -> list[str]:
    """
    Globs (without a site prefix) covering the startup hooks and the runtime's dependency
    closure: what must stay protected even when ``protect_site_packages`` is false. The closure
    comes from installed metadata, unioned with ``FALLBACK_CLOSURE``.
    """
    names = {RUNTIME_PACKAGE, *FALLBACK_CLOSURE, *_top_level_names()}
    globs = list(STARTUP_HOOK_GLOBS)
    for name in sorted(names):
        if any(char in name for char in "[]?") or "*" in name.rstrip("*"):
            continue
        if name.endswith("*"):
            globs.append(name)
            continue
        globs += [name, f"{name}/**"]
        if not name.endswith((".py", ".so", ".pth", ".dist-info", ".libs")):
            globs.append(f"{name}-*.dist-info/**")
    return globs


def _dedupe(items: list[str]) -> list[str]:
    return list(dict.fromkeys(items))


def effective_globs(config: IntegrityConfig) -> tuple[list[str], list[str]]:
    """
    The include/exclude lists CI signs: the config's, the manifest files, and the site globs.
    With ``protect_site_packages`` every file of purelib/platlib is covered; without it, still
    the startup hooks, ``lokstep_runtime`` and its dependency closure.
    """
    if config.protect_site_packages:
        site = [prefix + "**" for prefix in SITE_PREFIXES]
    else:
        site = [prefix + glob for prefix in SITE_PREFIXES for glob in runtime_closure_globs()]
    include = _dedupe([*config.include, *site])
    exclude = _dedupe([*config.exclude, *MANIFEST_EXCLUDES])
    return include, exclude
