"""Code-injection paths the integrity check cannot see (ruling R28).

Integrity covers the protected root and site-packages. Python can also import code from places
outside them, which would run with no checksum ever looked at. Outside dev mode the orchestrator
refuses to start, before it trusts the integrity result, when any of these holds:

a. the user site is enabled (``site.ENABLE_USER_SITE`` true, or ``sys.flags.no_user_site`` false)
   and the user site directory exists;
b. ``site.getsitepackages()`` lists an existing directory other than the protected purelib and
   platlib, or ``sys.path`` holds an existing entry outside the root, purelib, platlib and the
   standard library (its ``lib-dynload`` and its zip archive included). Paths are compared by
   realpath, so a symlink inside the root that points out of it is outside;
c. ``PYTHONPATH``, ``PYTHONHOME``, ``PYTHONUSERBASE`` or ``PYTHONSTARTUP`` is set (non-empty) to
   anything outside the protected root. Every ``PYTHONPATH`` entry must be inside it, and an empty
   entry (the current directory) is refused.

The refusal is ``UNEXPECTED_PROTECTED_FILE`` (exit 2) with a detail naming the path. Run the
validator with ``python -I`` (no script directory, no user site, no ``PYTHON*`` variables) and set
``PYTHONNOUSERSITE=1`` in the image.

``InterpreterPaths`` is a snapshot of the interpreter's paths; tests pass their own.
"""

from __future__ import annotations

import os
import site
import sys
import sysconfig
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.integrity import config as integrity_config
from lokstep_runtime.integrity.config import IntegrityConfig
from lokstep_runtime.manifest._encoding import safe_repr

__all__ = ["CODE_PATH_ENV_VARS", "InterpreterPaths", "check_code_paths"]

CODE_PATH_ENV_VARS = ("PYTHONPATH", "PYTHONHOME", "PYTHONUSERBASE", "PYTHONSTARTUP")
_ADVICE = "run the validator with python -I and set PYTHONNOUSERSITE=1"


@dataclass(frozen=True)
class InterpreterPaths:
    """
    The paths an interpreter imports from. ``stdlib`` lists the standard library directories
    (``stdlib``, ``platstdlib`` and ``lib-dynload``); ``zip_paths`` the standard library archive.
    """

    user_site_enabled: bool
    user_site: str | None
    site_packages: tuple[str, ...]
    sys_path: tuple[str, ...]
    stdlib: tuple[str, ...]
    zip_paths: tuple[str, ...]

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


def check_code_paths(
    config: IntegrityConfig,
    env: Mapping[str, str],
    interpreter: InterpreterPaths | None = None,
) -> None:
    """Raise ``UNEXPECTED_PROTECTED_FILE`` for any rule of the module docstring that holds."""
    interpreter = interpreter or InterpreterPaths.current()
    root = _real(config.root)
    site_dirs = [_real(path) for path in integrity_config.resolve_site_dirs(config).values()]
    stdlib = [_real(path) for path in interpreter.stdlib]
    zips = {_real(path) for path in interpreter.zip_paths}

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
    allowed = [root, *site_dirs, *stdlib]
    for entry in interpreter.sys_path:
        real = _real(entry)
        if real in zips or _within(real, allowed) or not _exists(real):
            continue
        raise _refuse(
            f"sys.path holds {_show(real)}, outside the protected root {_show(root)}, "
            f"site-packages and the standard library ({_ADVICE})"
        )

    # (c) the interpreter's environment variables.
    for name in CODE_PATH_ENV_VARS:
        value = env.get(name)
        if not value:
            continue
        entries = value.split(os.pathsep) if name == "PYTHONPATH" else [value]
        for entry in entries:
            if not entry:
                raise _refuse(
                    f"{name} holds an empty entry (the current directory), outside the protected "
                    f"root {_show(root)} ({_ADVICE})"
                )
            if not _within(_real(Path(entry)), [root]):
                raise _refuse(
                    f"{name} points outside the protected root {_show(root)}: "
                    f"{_show(entry)} ({_ADVICE})"
                )
