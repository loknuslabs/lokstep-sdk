"""Code-injection paths the integrity check cannot see (ruling R28).

Integrity covers the protected root and site-packages. Python can also import code from places
outside them, which would run with no checksum ever looked at. Outside dev mode the orchestrator
refuses to start, before it trusts the integrity result, when any of these holds:

a. the user site is enabled (``site.ENABLE_USER_SITE`` true, or ``sys.flags.no_user_site`` false)
   and the user site directory exists;
b. ``site.getsitepackages()`` lists an existing directory other than the protected purelib and
   platlib, or ``sys.path`` holds an existing entry outside the protected root, purelib, platlib
   and the standard library (its ``lib-dynload`` and its zip archive included). Paths are
   compared by realpath, so a symlink inside the root that points out of it is outside. A
   directory under the root is protected only when the checksum manifest's globs cover it: an
   integrity-excluded subtree (``media/``, ``staticfiles/``, ``runtime/``, ``logs/``) is refused.
   The interpreter's scripts directory (where ``gunicorn``, ``celery`` and ``lokstep-runtime``
   live, and which a console script puts on ``sys.path``) is accepted only while it holds nothing
   importable: no ``*.py``, ``*.pyc``, ``*.pyd``, ``*.so`` or ``*.pth`` file and no subdirectory
   (ruling R32). That rule is applied before root coverage (ruling R34): an in-root venv's
   scripts directory (``/app/.venv/bin`` with ``.venv/**`` excluded) is accepted while clean;
c. the environment can load code the integrity check never sees (ruling R53, amended by R55): a
   ``PYTHON*`` variable of ``REFUSED_PYTHON_ENV_VARS`` (the ones CPython 3.10-3.14 reads that change
   which code or bytecode is loaded, or run code at startup) is set (non-empty; CPython ignores
   empty ones), or any ``LD_*``/``DYLD_*`` variable (the dynamic loader: ``LD_PRELOAD``,
   ``LD_AUDIT``, ``LD_LIBRARY_PATH``, ...) or ``OPENSSL_CONF``/``OPENSSL_MODULES``/
   ``OPENSSL_ENGINES`` (an OpenSSL provider ``.so`` loaded when ``ssl`` starts) is present at all.
   Other ``PYTHON*`` names are accepted: base images set ``PYTHON_VERSION``, ``PYTHON_SHA256``,
   ``PYTHON_PIP_VERSION``, ... and CPython never reads them. The denylist is defence in depth: the
   validator runs under ``python -I``, and ``guard()`` requires it, so the interpreter itself
   ignores every ``PYTHON*`` variable; the validator reads ``os.environ`` because it is the
   environment the server it hands over to inherits. ``PYTHONPYCACHEPREFIX`` (bytecode read from
   outside the tree) and ``PYTHONPLATLIBDIR`` (a relocated standard library, ``sitecustomize``
   included) are the reproduced bypasses;
d. this interpreter already reads code from outside the tree: ``sys.pycache_prefix`` is set
   (``PYTHONPYCACHEPREFIX``, ``-X pycache_prefix``), or ``sys.platlibdir`` differs from
   ``[integrity] platlibdir`` (default ``lib``), which ``lokstep-runtime hash`` confirmed for the
   image's interpreter.

The refusal is ``UNEXPECTED_PROTECTED_FILE`` (exit 2) with a detail naming the path or variable.
Start every Python process of the image with ``python -I -B`` (no script directory, no user site,
no ``PYTHON*`` variables, no bytecode writes); the Django integration's ``guard()`` refuses to
serve otherwise. These checks run inside the interpreter they judge: code that ran before them
(a patched interpreter, a modified base image) is out of reach (design D15).

``InterpreterPaths`` is a snapshot of the interpreter's paths; tests pass their own.
"""

from __future__ import annotations

import os
import site
import sys
import sysconfig
import unicodedata
from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.integrity import config as integrity_config
from lokstep_runtime.integrity._walk import compile_matcher, split_globs
from lokstep_runtime.integrity.config import IntegrityConfig, effective_globs
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = [
    "CODE_PATH_ENV_VARS",
    "REFUSED_ENV_PREFIXES",
    "REFUSED_ENV_VARS",
    "REFUSED_PYTHON_ENV_VARS",
    "InterpreterPaths",
    "check_code_paths",
    "refused_environment",
]

# Ruling R55: the PYTHON* variables CPython 3.10-3.14 reads that can change which code or bytecode
# is loaded, or run code at startup. Refused when non-empty. Every other PYTHON* name is accepted
# (PYTHON_VERSION and PYTHON_SHA256 of the official images, PYTHONUNBUFFERED, PYTHONMALLOC, ...):
# PYTHONSAFEPATH and PYTHONNOUSERSITE only take import locations away, the rest tune output,
# encodings, hashing, allocators, debugging or threads, or are not read by CPython at all.
REFUSED_PYTHON_ENV_VARS = frozenset(
    {
        "PYTHONPATH",  # prepends import directories to sys.path
        "PYTHONHOME",  # relocates the standard library and site-packages
        "PYTHONSTARTUP",  # a file executed before the interactive prompt
        "PYTHONUSERBASE",  # relocates the user site (its site-packages and .pth files)
        "PYTHONPYCACHEPREFIX",  # bytecode read from (and written to) a tree outside the app
        "PYTHONPLATLIBDIR",  # relocates the platform standard library, sitecustomize included
        "PYTHONEXECUTABLE",  # (macOS) sets sys.executable, from which prefix and pyvenv.cfg follow
        "PYTHONINSPECT",  # enters the interactive prompt after the script: code read from stdin
        "PYTHONBREAKPOINT",  # a dotted callable imported and called by breakpoint()
        "PYTHONCASEOK",  # case-insensitive imports: a file differing only in case can be imported
        "PYTHON_PRESITE",  # (3.13+ debug builds) a module imported before site
        "PYTHON_FROZEN_MODULES",  # "off" imports the frozen stdlib modules from disk instead
        "PYTHONWARNINGS",  # a filter category such as mod.Cls imports mod at startup
        "PYTHONOPTIMIZE",  # loads the .opt-1/.opt-2 bytecode instead and strips assert statements
    }
)
# Refused whenever present, even empty: the dynamic loader and OpenSSL read them before Python.
REFUSED_ENV_PREFIXES = ("LD_", "DYLD_")
REFUSED_ENV_VARS = ("OPENSSL_CONF", "OPENSSL_MODULES", "OPENSSL_ENGINES")
# Kept for callers of the R28 API: all of them are in REFUSED_PYTHON_ENV_VARS.
CODE_PATH_ENV_VARS = ("PYTHONPATH", "PYTHONHOME", "PYTHONUSERBASE", "PYTHONSTARTUP")
_ADVICE = "start Python as python -I -B"


@dataclass(frozen=True)
class InterpreterPaths:
    """
    The paths an interpreter imports from. ``stdlib`` lists the standard library directories
    (``stdlib``, ``platstdlib`` and ``lib-dynload``); ``zip_paths`` the standard library archive;
    ``scripts`` the interpreter's scripts directory (``sysconfig.get_paths()["scripts"]``).
    """

    user_site_enabled: bool
    user_site: str | None
    site_packages: tuple[str, ...]
    sys_path: tuple[str, ...]
    stdlib: tuple[str, ...]
    zip_paths: tuple[str, ...]
    scripts: str | None = None
    # ``sys.pycache_prefix`` and ``sys.platlibdir`` (rule d).
    pycache_prefix: str | None = None
    platlibdir: str = integrity_config.DEFAULT_PLATLIBDIR
    # ``sys.flags.isolated`` / ``sys.flags.dont_write_bytecode`` (``python -I -B``): required by
    # ``guard()`` only, so the snapshot defaults to the unsafe answer.
    isolated: bool = False
    dont_write_bytecode: bool = False

    @classmethod
    def current(cls) -> InterpreterPaths:
        """This interpreter's paths."""
        try:
            user_site: str | None = site.getusersitepackages()
        except Exception:
            user_site = None
        try:
            site_packages = tuple(site.getsitepackages())
        except Exception:
            site_packages = ()
        paths = sysconfig.get_paths()
        stdlib = [paths.get("stdlib"), paths.get("platstdlib")]
        stdlib += [os.path.join(path, "lib-dynload") for path in list(stdlib) if path]
        version = f"python{sys.version_info.major}{sys.version_info.minor}.zip"
        zips = {os.path.join(os.path.dirname(path), version) for path in stdlib[:2] if path}
        zips.add(os.path.join(sys.base_prefix, "lib", version))
        return cls(
            user_site_enabled=bool(site.ENABLE_USER_SITE) or not sys.flags.no_user_site,
            user_site=user_site,
            site_packages=site_packages,
            sys_path=tuple(sys.path),
            stdlib=tuple(dict.fromkeys(path for path in stdlib if path)),
            zip_paths=tuple(sorted(zips)),
            scripts=paths.get("scripts"),
            pycache_prefix=sys.pycache_prefix,
            platlibdir=sys.platlibdir,
            isolated=bool(sys.flags.isolated),
            dont_write_bytecode=bool(sys.flags.dont_write_bytecode),
        )


def _show(value: object) -> str:
    """A path for a detail: ASCII-safe, long enough to name a real path."""
    return safe_repr(value, 1024)


def _real(path: str | os.PathLike) -> str:
    return os.path.realpath(os.fspath(path) or os.curdir)


def _within(path: str, parents: Iterable[str]) -> bool:
    for parent in parents:
        try:
            if os.path.commonpath([path, parent]) == parent:
                return True
        except ValueError:
            continue
    return False


def _exists(path: str) -> bool:
    try:
        return os.path.exists(path)
    except (OSError, ValueError):
        return True  # cannot tell: fail closed


def _refuse(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.UNEXPECTED_PROTECTED_FILE, detail)


class _RootCoverage:
    """Which directories and files under the root the checksum manifest actually protects."""

    def __init__(self, root: str, include: Iterable[str], exclude: Iterable[str]):
        self.root = root
        self.matcher = compile_matcher(split_globs(include)[""], split_globs(exclude)[""])

    def _relative(self, real: str) -> str | None:
        """The root-relative key of ``real`` ("" for the root), or None when outside the root."""
        if not _within(real, [self.root]):
            return None
        relative = os.path.relpath(real, self.root).replace(os.sep, "/")
        return "" if relative == "." else unicodedata.normalize("NFC", relative)

    def _pruned(self, relative: str) -> bool:
        parts = relative.split("/")
        return any(self.matcher.prunes("/".join(parts[:i])) for i in range(1, len(parts) + 1))

    def directory(self, real: str) -> bool | None:
        """None outside the root; else whether code imported from this directory is verified."""
        relative = self._relative(real)
        if relative is None:
            return None
        if relative == "":
            return True
        excluded = self.matcher.exclude is not None and self.matcher.exclude.fullmatch(relative)
        if excluded or self._pruned(relative):
            return False
        return all(self.matcher.covers(f"{relative}/{probe}") for probe in _PROBES)

    def file(self, real: str) -> bool | None:
        relative = self._relative(real)
        if relative is None:
            return None
        return relative != "" and not self._pruned(relative) and self.matcher.covers(relative)


# Module names a directory on sys.path would serve; each must be covered by the manifest globs.
_PROBES = ("__lokstep_probe__.py", "__lokstep_probe__/__init__.py")
# What a directory on sys.path can import from (any subdirectory may be a namespace package).
_IMPORTABLE_SUFFIXES = (".py", ".pyc", ".pyd", ".so", ".pth")


def _importable_entry(directory: str) -> str | None:
    """The first importable entry of ``directory`` (ruling R32), or a reason it cannot be listed."""
    try:
        with os.scandir(directory) as entries:
            for entry in entries:
                try:
                    is_dir = entry.is_dir()
                except OSError:
                    is_dir = True  # cannot tell: fail closed
                if is_dir or entry.name.endswith(_IMPORTABLE_SUFFIXES):
                    return os.path.join(directory, entry.name)
    except OSError as error:
        return f"{directory} (cannot be listed: {error.strerror or type(error).__name__})"
    return None


def check_code_paths(
    config: IntegrityConfig,
    env: Mapping[str, str],
    interpreter: InterpreterPaths | None = None,
    *,
    include: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
) -> None:
    """
    Raise ``UNEXPECTED_PROTECTED_FILE`` for any rule of the module docstring that holds.

    ``include``/``exclude`` are the protected-tree globs: the signed checksum manifest's, or (when
    the build ships none) ``effective_globs(config)``. A directory under the root counts as
    protected only when those globs cover the modules it would serve, so an excluded subtree
    (``media/``, ``runtime/``, ...) is refused like any other unverified path.
    """
    interpreter = interpreter or InterpreterPaths.current()
    if include is None or exclude is None:
        local_include, local_exclude = effective_globs(config)
        include = local_include if include is None else include
        exclude = local_exclude if exclude is None else exclude
    root = _real(config.root)
    coverage = _RootCoverage(root, include, exclude)
    site_dirs = [_real(path) for path in integrity_config.resolve_site_dirs(config).values()]
    stdlib = [_real(path) for path in interpreter.stdlib]
    zips = {_real(path) for path in interpreter.zip_paths}
    scripts = _real(interpreter.scripts) if interpreter.scripts else None

    # (a) the user site.
    if interpreter.user_site_enabled and interpreter.user_site:
        user_site = _real(interpreter.user_site)
        if _exists(user_site):
            raise _refuse(
                f"the user site directory {_show(user_site)} exists and the user site is "
                f"enabled: code there is not protected ({_ADVICE})"
            )

    # (b) site directories and sys.path.
    for entry in interpreter.site_packages:
        real = _real(entry)
        if real not in site_dirs and _exists(real):
            raise _refuse(
                f"site.getsitepackages() lists {_show(real)}, which is not the protected "
                f"site-packages ({', '.join(_show(path) for path in site_dirs)})"
            )
    for entry in interpreter.sys_path:
        real = _real(entry)
        if real in zips or _within(real, [*site_dirs, *stdlib]) or not _exists(real):
            continue
        protected = coverage.directory(real)
        # Ruling R34: the scripts rule (R32) comes before root coverage, so an in-root venv's
        # ``bin`` (``/app/.venv/bin`` with ``.venv/**`` excluded) is accepted while it is clean.
        if scripts is not None and real == scripts:
            offending = _importable_entry(real)
            if offending is None or protected:
                continue  # R32: nothing importable, or every file in it is hashed anyway
            raise _refuse(
                f"sys.path holds the scripts directory {_show(real)}, which contains the "
                f"importable entry {_show(offending)} ({_ADVICE})"
            )
        if protected:
            continue
        if protected is False:
            raise _refuse(
                f"sys.path holds {_show(real)}, inside the root but not covered by the checksum "
                f"manifest (an excluded or unlisted directory) ({_ADVICE})"
            )
        raise _refuse(
            f"sys.path holds {_show(real)}, outside the protected root {_show(root)}, "
            f"site-packages and the standard library ({_ADVICE})"
        )

    # (c) the environment (rulings R53, R55).
    refused = refused_environment(env)
    if refused is not None:
        raise _refuse(
            f"the environment variable {_show(refused)} is set: it can make this interpreter, or "
            "a server started from this environment, load code the integrity check never sees "
            "(refused: the PYTHON* variables that change which code or bytecode Python loads, "
            f"{', '.join(sorted(REFUSED_PYTHON_ENV_VARS))}, when set; LD_*, DYLD_* and "
            f"{', '.join(REFUSED_ENV_VARS)} even empty) ({_ADVICE})"
        )

    # (d) what this interpreter already reads from outside the tree.
    if interpreter.pycache_prefix is not None:
        raise _refuse(
            f"sys.pycache_prefix is {_show(interpreter.pycache_prefix)}: bytecode would be read "
            "from outside the protected tree (PYTHONPYCACHEPREFIX or -X pycache_prefix) "
            f"({_ADVICE})"
        )
    if interpreter.platlibdir != config.platlibdir:
        raise _refuse(
            f"sys.platlibdir is {_show(interpreter.platlibdir)}, not {_show(config.platlibdir)} "
            "(lokstep.toml [integrity] platlibdir, confirmed at hash time): the standard library "
            f"would be read from elsewhere (PYTHONPLATLIBDIR) ({_ADVICE})"
        )


def refused_environment(env: Mapping[str, str]) -> str | None:
    """The first (sorted) variable of ``env`` that rule (c) refuses, or None."""
    for name in sorted(env):
        if name.startswith(REFUSED_ENV_PREFIXES) or name in REFUSED_ENV_VARS:
            return name
        if name in REFUSED_PYTHON_ENV_VARS and env[name]:
            return name
    return None
