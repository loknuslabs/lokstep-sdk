"""``DjangoInstallationStore``: the installation store in the app's database (design D13).

One ``Installation`` row (primary key ``SINGLETON_ID``) holds the deployment's installation ID and
its last signed license response. Every replica that shares the database shares the ID, so they
share one LokSTEP activation.

**Concurrent first starts converge.** ``get_or_create_installation_id`` looks the row up; when it
is missing it opens a transaction, looks again with ``select_for_update`` (a row lock where the
backend has one) and inserts the row with the fixed primary key. Two replicas inserting at once
collide on that key: the loser's ``IntegrityError`` rolls its transaction back and it reads the
winner's ID. SQLite has no row locks and may answer "database is locked" to one of two writers;
that ``OperationalError`` is retried the same way (bounded, with a short random backoff).

The database is the ``default`` alias unless the setting ``LOKSTEP_RUNTIME_DB_ALIAS`` names
another. The table comes from ``migrate lokstep_runtime``, which ``lokstep-runtime validate
--django`` runs after integrity has passed; a missing table is ``INSTALLATION_ID_UNAVAILABLE``.

Like ``FileInstallationStore``, database failures surface as ``ValidationFailure`` (never a
traceback); a corrupt stored response loads as None (it only costs the offline fallback) and a
corrupt installation ID fails closed (a new ID would be a new activation). Error details name the
exception type only, never connection strings.
"""

from __future__ import annotations

import json
import logging
import random
import time
import uuid
from datetime import UTC, datetime

from django.conf import settings
from django.db import DatabaseError, IntegrityError, OperationalError, connections, transaction

from lokstep_runtime.django.models import SINGLETON_ID, Installation
from lokstep_runtime.errors import ErrorCode, ValidationFailure
from lokstep_runtime.installation.store import StoredEnvelope, valid_installation_id
from lokstep_runtime.manifest._encoding import safe_repr
from lokstep_runtime.manifest.canonical import parse_strict_json

__all__ = ["ALIAS_SETTING", "DEFAULT_ALIAS", "DjangoInstallationStore"]

logger = logging.getLogger("lokstep_runtime")

ALIAS_SETTING = "LOKSTEP_RUNTIME_DB_ALIAS"
DEFAULT_ALIAS = "default"
CREATE_ATTEMPTS = 10
_MAX_ENVELOPE_CHARS = 1024 * 1024
_MIGRATE_HINT = "run `lokstep-runtime validate --django` (it runs `migrate lokstep_runtime`) first"


def _unavailable(detail: str) -> ValidationFailure:
    return ValidationFailure(ErrorCode.INSTALLATION_ID_UNAVAILABLE, detail)


class DjangoInstallationStore:
    """An ``InstallationStore`` in database ``alias``. Raises only ``ValidationFailure``."""

    def __init__(self, alias: str | None = None):
        if alias is None:
            alias = getattr(settings, ALIAS_SETTING, None) or DEFAULT_ALIAS
        self.alias = alias

    def __repr__(self) -> str:
        return f"DjangoInstallationStore(alias={self.alias!r})"

    # --- helpers ---------------------------------------------------------------------------

    def _fresh_connection(self) -> None:
        """Drop a broken or expired connection first (the revalidator thread runs for days)."""
        connection = connections[self.alias]
        if not connection.in_atomic_block:
            connection.close_if_unusable_or_obsolete()

    def _rows(self):
        return Installation.objects.using(self.alias).filter(pk=SINGLETON_ID)

    def _lookup(self, *, lock: bool) -> Installation | None:
        rows = self._rows()
        if lock:
            rows = rows.select_for_update()
        found = list(rows[:1])
        return found[0] if found else None

    def _checked(self, installation_id: object) -> str:
        if not valid_installation_id(installation_id):
            # Never replace it: a new ID would be a new activation. An operator must look.
            raise _unavailable(
                f"the stored installation ID {safe_repr(installation_id)} in database "
                f"{self.alias!r} is corrupt (expected 1-64 characters from A-Z, a-z, 0-9 and '-'); "
                "restore it, or delete the lokstep_runtime_installation row to register this "
                "deployment as a new installation"
            )
        return installation_id  # type: ignore[return-value]

    def _db_time(self, moment: datetime) -> datetime:
        moment = moment.astimezone(UTC)
        return moment if settings.USE_TZ else moment.replace(tzinfo=None)

    # --- installation ID -------------------------------------------------------------------

    def get_or_create_installation_id(self) -> str:
        try:
            self._fresh_connection()
            row = self._lookup(lock=False)
            if row is not None:
                return self._checked(row.installation_id)
            return self._create()
        except ValidationFailure:
            raise
        except DatabaseError as error:
            raise _unavailable(
                f"the installation ID in database {self.alias!r} cannot be read or created "
                f"({type(error).__name__}); {_MIGRATE_HINT}"
            ) from None

    def _create(self) -> str:
        last: DatabaseError | None = None
        for attempt in range(CREATE_ATTEMPTS):
            try:
                with transaction.atomic(using=self.alias):
                    row = self._lookup(lock=True)
                    if row is not None:
                        return self._checked(row.installation_id)
                    created = str(uuid.uuid4())
                    Installation.objects.using(self.alias).create(
                        id=SINGLETON_ID, installation_id=created
                    )
            except IntegrityError as error:
                last = error  # another replica inserted first: read its ID
            except OperationalError as error:
                last = error  # SQLite "database is locked" between two writers
                time.sleep(min(0.5, 0.01 * 2**attempt) * (0.5 + random.random()))
            else:
                logger.info(
                    "lokstep-runtime created installation ID %s in database %r", created, self.alias
                )
                return created
            row = self._lookup(lock=False)
            if row is not None:
                return self._checked(row.installation_id)
        raise _unavailable(
            f"the installation ID in database {self.alias!r} could not be created after "
            f"{CREATE_ATTEMPTS} attempts ({type(last).__name__})"
        )

    # --- last license envelope -------------------------------------------------------------

    def load_last_envelope(self) -> StoredEnvelope | None:
        try:
            self._fresh_connection()
            row = self._lookup(lock=False)
        except DatabaseError as error:
            logger.warning(
                "lokstep-runtime cannot read the stored license response from database %r (%s)",
                self.alias,
                type(error).__name__,
            )
            return None
        if row is None or row.last_envelope is None:
            return None
        text = row.last_envelope
        try:
            if not isinstance(text, str) or len(text) > _MAX_ENVELOPE_CHARS:
                raise ValueError("the stored text is too large or not text")
            return StoredEnvelope.from_json(parse_strict_json(text))
        except (TypeError, ValueError) as error:
            # Fail toward revalidation: a corrupt cache only costs the offline fallback.
            logger.warning(
                "lokstep-runtime ignores the corrupt stored license response in database %r (%s)",
                self.alias,
                error,
            )
            return None

    def save_envelope(self, env: StoredEnvelope) -> None:
        if not isinstance(env, StoredEnvelope):
            raise TypeError("save_envelope takes a StoredEnvelope")
        text = json.dumps(env.to_json(), sort_keys=True, separators=(",", ":"))
        values = {
            "last_envelope": text,
            "last_envelope_received_at": self._db_time(env.received_at),
        }
        try:
            self._fresh_connection()
            if not self._rows().update(**values):
                self.get_or_create_installation_id()
                self._rows().update(**values)
        except ValidationFailure:
            raise
        except DatabaseError as error:
            raise _unavailable(
                f"the license response cannot be saved in database {self.alias!r} "
                f"({type(error).__name__})"
            ) from None

    def clear_envelope(self) -> None:
        try:
            self._fresh_connection()
            self._rows().update(last_envelope=None, last_envelope_received_at=None)
        except DatabaseError as error:
            raise _unavailable(
                f"the stored license response in database {self.alias!r} cannot be removed "
                f"({type(error).__name__})"
            ) from None
