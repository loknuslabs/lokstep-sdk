"""``FileInstallationStore``: the installation store in a directory (design D13).

Layout of ``path`` (created with mode 0700 when missing)::

    installation-id          the ID, a uuid4 string, mode 0600, written once
    license-envelope.json    the last signed valid license response (``StoredEnvelope.to_json``)
    .installation-id.lock    an advisory ``flock`` lock, held only while creating the ID

Replicas that share the directory (a shared volume) share the ID. Creating it is race-free: the
creator takes an exclusive ``flock`` on the lock file, looks again, and only if the ID is still
missing writes it to a temporary file in the same directory, fsyncs it and moves it into place with
``os.replace``. A process that loses the race re-reads the winner's ID. The kernel drops the lock if
the holder dies, so a crash never leaves a stale lock. Every write is atomic (temp file, then
``os.replace``) with mode 0600.


POSIX only (``fcntl``), which is all v1 needs: images are Docker (D12). ``flock`` on NFS is
emulated by the kernel; prefer the Django store (Task 17) for replicas on different hosts.
"""

from __future__ import annotations

import json
import logging
import os
import tempfile
import uuid
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation.store import StoredEnvelope, valid_installation_id
from lokstep_runtime.manifest.canonical import parse_strict_json

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows; v1 images are Linux
    fcntl = None  # type: ignore[assignment]

__all__ = ["ENVELOPE_FILE", "ID_FILE", "LOCK_FILE", "FileInstallationStore"]

logger = logging.getLogger("lokstep_runtime")

ID_FILE = "installation-id"
ENVELOPE_FILE = "license-envelope.json"
LOCK_FILE = ".installation-id.lock"
_MAX_ENVELOPE_BYTES = 1024 * 1024


def _unavailable(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.INSTALLATION_ID_UNAVAILABLE, detail)


def _reason(error: OSError) -> str:
    return error.strerror or type(error).__name__


def _fsync_directory(directory: Path) -> None:
    try:
        fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def _atomic_write(path: Path, data: bytes) -> None:
    """Write ``data`` to ``path`` atomically with mode 0600 (temp file in the same directory)."""
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            os.fchmod(handle.fileno(), 0o600)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    except BaseException:
        try:
            os.unlink(temp)
        except OSError:
            pass
        raise
    _fsync_directory(path.parent)


class FileInstallationStore:
    """An ``InstallationStore`` in the directory ``path``. Raises only ``ValidationFailure``."""

    def __init__(self, path: str | os.PathLike):
        self.path = Path(path)

    # --- installation ID ---------------------------------------------------------------------

    def _read_id(self) -> str | None:
        """The stored ID, or None when there is none yet. A corrupt ID fails closed."""
        id_path = self.path / ID_FILE
        try:
            raw = id_path.read_bytes()
        except FileNotFoundError:
            return None
        try:
            value = raw.decode("ascii")
        except UnicodeDecodeError:
            value = None
        if value is not None and value.endswith("\n"):
            value = value[:-1]
        if not valid_installation_id(value):
            # Never replace it: a new ID would be a new activation. An operator must look.
            raise _unavailable(
                f"{id_path} is corrupt (expected 1-64 characters from A-Z, a-z, 0-9 and '-'); "
                "restore it, or delete it to register this deployment as a new installation"
            )
        return value

    @contextmanager
    def _lock(self) -> Iterator[None]:
        if fcntl is None:  # pragma: no cover
            raise _unavailable("FileInstallationStore needs POSIX file locks (fcntl)")
        fd = os.open(self.path / LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    def get_or_create_installation_id(self) -> str:
        try:
            existing = self._read_id()
            if existing is not None:
                return existing
            self.path.mkdir(mode=0o700, parents=True, exist_ok=True)
            with self._lock():
                existing = self._read_id()  # another process may have won the race
                if existing is not None:
                    return existing
                created = str(uuid.uuid4())
                _atomic_write(self.path / ID_FILE, created.encode("ascii"))
                logger.info("lokstep-runtime created installation ID %s in %s", created, self.path)
                return created
        except ValidationFailure:
            raise
        except OSError as error:
            raise _unavailable(
                f"installation ID in {self.path} cannot be read or created ({_reason(error)})"
            ) from None

    # --- last license envelope ---------------------------------------------------------------

    def load_last_envelope(self) -> StoredEnvelope | None:
        envelope_path = self.path / ENVELOPE_FILE
        try:
            with open(envelope_path, "rb") as handle:
                raw = handle.read(_MAX_ENVELOPE_BYTES + 1)
        except FileNotFoundError:
            return None
        except OSError as error:
            logger.warning(
                "lokstep-runtime cannot read %s (%s); ignoring it", envelope_path, _reason(error)
            )
            return None
        try:
            if len(raw) > _MAX_ENVELOPE_BYTES:
                raise ValueError("file is too large")
            return StoredEnvelope.from_json(parse_strict_json(raw))
        except (TypeError, ValueError) as error:
            # Fail toward revalidation: a corrupt cache only costs the offline fallback.
            logger.warning(
                "lokstep-runtime ignores the corrupt stored license response %s (%s)",
                envelope_path,
                error,
            )
            return None

    def save_envelope(self, env: StoredEnvelope) -> None:
        if not isinstance(env, StoredEnvelope):
            raise TypeError("save_envelope takes a StoredEnvelope")
        data = json.dumps(env.to_json(), sort_keys=True, separators=(",", ":")).encode("utf-8")
        try:
            self.path.mkdir(mode=0o700, parents=True, exist_ok=True)
            _atomic_write(self.path / ENVELOPE_FILE, data)
        except OSError as error:
            raise _unavailable(
                f"license response cannot be saved in {self.path} ({_reason(error)})"
            ) from None

    def clear_envelope(self) -> None:
        try:
            (self.path / ENVELOPE_FILE).unlink(missing_ok=True)
        except OSError as error:
            raise _unavailable(
                f"stored license response in {self.path} cannot be removed ({_reason(error)})"
            ) from None
