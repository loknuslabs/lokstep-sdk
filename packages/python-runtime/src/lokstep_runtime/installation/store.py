"""The installation store (design D13, D18): one installation ID per deployment, and the last
signed license response.

Every replica of a deployment shares one store, so they share one installation ID and so one
LokSTEP activation. The Django backend (Task 17) keeps it in the app's database;
``FileInstallationStore`` keeps it in a directory (a volume shared by the replicas).

The stored envelope is only a cache for the offline fallback: ``validate_with_grace`` re-verifies
its signature, build and installation every time and never trusts a stored "valid" flag.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Any, Protocol, runtime_checkable

from lokstep_runtime.manifest._encoding import parse_timestamp

__all__ = [
    "INSTALLATION_ID_PATTERN",
    "STORED_ENVELOPE_FORMAT",
    "InstallationStore",
    "StoredEnvelope",
    "valid_installation_id",
]

# The backend's rule (``catalog/serializers/runtime_license_serializer.py``).
INSTALLATION_ID_PATTERN = re.compile(r"\A[A-Za-z0-9-]{1,64}\Z")
STORED_ENVELOPE_FORMAT = 1


def valid_installation_id(value: Any) -> bool:
    return isinstance(value, str) and INSTALLATION_ID_PATTERN.fullmatch(value) is not None


def _aware(value: Any, name: str) -> datetime:
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError(f"{name} must be a timezone-aware datetime")
    return value


# Stored times outside this range are corrupt: far-past or far-future values would overflow the
# grace arithmetic (Task 15 review).
_MIN_YEAR = 2000
_MAX_YEAR = 9998


def _in_range(value: datetime, name: str) -> datetime:
    """``value`` in UTC, if its UTC year is within 2000-9998; ValueError otherwise."""
    try:
        moment = value.astimezone(UTC)
    except (OverflowError, ValueError):
        raise ValueError(f"{name} is outside the supported range") from None
    if not _MIN_YEAR <= moment.year <= _MAX_YEAR:
        raise ValueError(f"{name} is outside the supported range ({_MIN_YEAR}-{_MAX_YEAR})")
    return moment


@dataclass(frozen=True)
class StoredEnvelope:
    """
    The last signed valid license response, as received.

    ``raw`` is the whole response body (``{"payload": ..., <envelope fields>}``). ``build_id`` and
    ``installation_id`` are what was sent (``build_id`` is None in dev mode) and ``issued_at`` is
    the signed payload's; all three are labels for lookup, re-checked against the signed payload on
    use. ``received_at`` is the local time the response arrived: the start of the grace window.
    """

    raw: dict
    build_id: str | None
    installation_id: str
    issued_at: datetime
    received_at: datetime

    def __post_init__(self) -> None:
        if not isinstance(self.raw, dict):
            raise ValueError("raw must be the response object")
        if self.build_id is not None and not isinstance(self.build_id, str):
            raise ValueError("build_id must be a string or None")
        if not isinstance(self.installation_id, str):
            raise ValueError("installation_id must be a string")
        _aware(self.issued_at, "issued_at")
        _aware(self.received_at, "received_at")

    def to_json(self) -> dict:
        """A plain JSON object; ``from_json`` reads it back."""
        return {
            "format": STORED_ENVELOPE_FORMAT,
            "raw": self.raw,
            "build_id": self.build_id,
            "installation_id": self.installation_id,
            "issued_at": self.issued_at.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "received_at": self.received_at.astimezone(UTC).isoformat(),
        }

    @classmethod
    def from_json(cls, data: Any) -> StoredEnvelope:
        """
        Read ``to_json`` output. Raises ValueError for anything else, including times whose UTC year
        is outside 2000-9998. Both times come back in UTC.
        """
        if not isinstance(data, dict) or data.get("format") != STORED_ENVELOPE_FORMAT:
            raise ValueError("not a stored license envelope (format 1)")
        received_at = data.get("received_at")
        if not isinstance(received_at, str):
            raise ValueError("received_at must be an ISO 8601 string")
        try:
            received = datetime.fromisoformat(received_at)
        except ValueError:
            raise ValueError("received_at is not an ISO 8601 time") from None
        received = _in_range(_aware(received, "received_at"), "received_at")
        return cls(
            raw=data.get("raw"),
            build_id=data.get("build_id"),
            installation_id=data.get("installation_id"),
            issued_at=_in_range(parse_timestamp(data.get("issued_at")), "issued_at"),
            received_at=received,
        )


@runtime_checkable
class InstallationStore(Protocol):
    """
    Where a deployment keeps its installation ID and last license response.

    ``get_or_create_installation_id`` must return the same ID to every replica and every restart;
    concurrent first calls must converge on one ID. ``load_last_envelope`` returns None when there
    is nothing usable (missing or corrupt), never raising for a corrupt record. ``clear_envelope``
    forgets the stored response; it is called when LokSTEP signs a refusal.
    """

    def get_or_create_installation_id(self) -> str: ...

    def load_last_envelope(self) -> StoredEnvelope | None: ...

    def save_envelope(self, env: StoredEnvelope) -> None: ...

    def clear_envelope(self) -> None: ...
