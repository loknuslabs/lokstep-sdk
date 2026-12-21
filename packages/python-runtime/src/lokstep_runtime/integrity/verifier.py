"""Verify the protected tree against the signed checksum manifest (startup side)."""

from __future__ import annotations

import os
import posixpath
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.integrity._glob import GlobError
from lokstep_runtime.integrity._walk import PYC_HINT, TreeError, digest_entry, is_sourceless_pyc
from lokstep_runtime.integrity.config import MANIFEST_EXCLUDES, IntegrityConfig
from lokstep_runtime.integrity.hasher import protected_entries
from lokstep_runtime.manifest._encoding import safe_repr
from lokstep_runtime.manifest.loader import ChecksumManifest, RuntimeManifest

__all__ = ["verify_integrity", "verify_tree"]


def _manifest_parts(manifest: Any) -> tuple[list[str], list[str], Mapping[str, str]]:
    if isinstance(manifest, Mapping):
        include, exclude, files = (
            manifest.get("include", []),
            manifest.get("exclude", []),
            manifest.get("files"),
        )
    else:
        include, exclude, files = manifest.include, manifest.exclude, manifest.files
    if not isinstance(files, Mapping):
        raise ValidationFailure(ErrorCode.CHECKSUM_MANIFEST_INVALID, "files must be an object")
    return list(include), list(exclude), files


_HEX_DIGEST = re.compile(r"[0-9a-f]{64}")


def _safe_value(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    return len(value) > 5 if value.startswith("link:") else bool(_HEX_DIGEST.fullmatch(value))


def _safe_key(key: Any) -> bool:
    if not isinstance(key, str) or not key or "\\" in key or "\x00" in key or key.startswith("/"):
        return False
    return posixpath.normpath(key) == key and ".." not in key.split("/")


def verify_tree(config: IntegrityConfig, checksum_manifest: ChecksumManifest | Mapping) -> None:
    """
    Compare the tree with the signed manifest. The include/exclude globs come from the manifest,
    never from ``config`` (whose ``root``/``purelib`` only say where to look). Raises
    ``ValidationFailure`` naming the first offending path in sorted order:
    ``CHECKSUM_MANIFEST_INVALID`` (unsafe path or digest), ``CHECKSUM_MISMATCH`` (changed or
    unreadable), ``PROTECTED_FILE_MISSING`` or ``UNEXPECTED_PROTECTED_FILE``.
    """
    include, exclude, expected = _manifest_parts(checksum_manifest)
    for key, value in expected.items():
        if not _safe_key(key) or not _safe_value(value):
            raise ValidationFailure(
                ErrorCode.CHECKSUM_MANIFEST_INVALID, f"unsafe entry {safe_repr(key)} in manifest"
            )
    for key in sorted(expected):
        if is_sourceless_pyc(key):
            raise ValidationFailure(
                ErrorCode.UNEXPECTED_PROTECTED_FILE,
                f"{safe_repr(key)} is sourceless bytecode ({PYC_HINT})",
            )
    exclude = [*exclude, *(glob for glob in MANIFEST_EXCLUDES if glob not in exclude)]

    try:
        actual = protected_entries(config, include, exclude)
    except GlobError as error:
        raise ValidationFailure(ErrorCode.CHECKSUM_MANIFEST_INVALID, str(error)) from None
    except re.error as error:  # defensive: every glob path should already raise GlobError
        raise ValidationFailure(
            ErrorCode.CHECKSUM_MANIFEST_INVALID, f"a manifest glob is not a valid pattern ({error})"
        ) from None
    except TreeError as error:
        if error.unexpected:
            code = ErrorCode.UNEXPECTED_PROTECTED_FILE
        else:
            code = ErrorCode.CHECKSUM_MISMATCH
        raise ValidationFailure(code, str(error)) from None

    for key in sorted(set(expected) | set(actual)):
        if key not in actual:
            raise ValidationFailure(
                ErrorCode.PROTECTED_FILE_MISSING, f"{safe_repr(key)} is missing"
            )
        if key not in expected:
            hint = f" ({PYC_HINT})" if key.endswith(".pyc") else ""
            raise ValidationFailure(
                ErrorCode.UNEXPECTED_PROTECTED_FILE,
                f"{safe_repr(key)} is not in the manifest{hint}",
            )
        try:
            digest = digest_entry(actual[key])
        except FileNotFoundError:
            raise ValidationFailure(
                ErrorCode.PROTECTED_FILE_MISSING, f"{safe_repr(key)} is missing"
            ) from None
        except OSError as error:
            raise ValidationFailure(
                ErrorCode.CHECKSUM_MISMATCH,
                f"{safe_repr(key)} cannot be read ({error.strerror or error})",
            ) from None
        if digest != expected[key]:
            raise ValidationFailure(
                ErrorCode.CHECKSUM_MISMATCH, f"{safe_repr(key)} does not match the manifest"
            )


def verify_integrity(
    config: IntegrityConfig, runtime: RuntimeManifest, checksums: ChecksumManifest
) -> None:
    """
    Check the signed manifests agree with each other and with the config (algorithm, manifest
    name, root), then verify the tree. Mismatches are ``CHECKSUM_MANIFEST_INVALID``.
    """
    integrity = runtime.policy.integrity
    invalid = ErrorCode.CHECKSUM_MANIFEST_INVALID
    if integrity.algorithm != "sha256" or checksums.algorithm != "sha256":
        raise ValidationFailure(
            invalid,
            f"unsupported algorithm {safe_repr(integrity.algorithm)}/"
            f"{safe_repr(checksums.algorithm)}, expected sha256",
        )
    if integrity.manifest != "checksums.json":
        raise ValidationFailure(
            invalid, f"runtime manifest names {safe_repr(integrity.manifest)}, not checksums.json"
        )
    if os.path.normpath(checksums.root) != os.path.normpath(os.fspath(Path(config.root))):
        raise ValidationFailure(
            invalid,
            f"checksum manifest root {safe_repr(checksums.root)} is not the configured root "
            f"{safe_repr(os.fspath(config.root))}",
        )
    verify_tree(config, checksums)
