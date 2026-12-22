"""What ``startup.validate()`` returns, and the process exit code for it (design §10)."""

from __future__ import annotations

import threading
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from lokstep_runtime._state import is_validated
from lokstep_runtime.errors import EXIT_INTERNAL, EXIT_OK, ValidationFailure

if TYPE_CHECKING:
    from lokstep_runtime.licensing.client import LicenseResult
    from lokstep_runtime.licensing.revalidator import Revalidator

__all__ = ["ValidationResult", "exit_code_for", "is_validated"]


@dataclass(frozen=True)
class ValidationResult:
    """
    The outcome of one startup validation.

    ``ok`` is true when the process may start; ``errors`` then is empty. Otherwise it holds the
    refusal (validation stops at the first one). ``build`` and ``policy`` are the signed runtime
    manifest's ``build`` and ``policy`` objects once it verified (None in dev mode or before).
    ``revalidator`` is the running ``Revalidator`` when licensing is required and one was asked
    for. ``license`` is the accepted license result (None when licensing is not required), and
    ``update_check`` the background update-check thread when one was started.
    """

    ok: bool
    errors: list[ValidationFailure]
    build: dict | None
    policy: dict | None
    dev_mode: bool
    revalidator: Revalidator | None
    license: LicenseResult | None = None
    update_check: threading.Thread | None = field(default=None, repr=False)


def exit_code_for(result: ValidationResult) -> int:
    """
    0 when ``result.ok``; otherwise the first error's ``ErrorCode.exit_code`` (2 integrity,
    3 licensing, 4 manifest/config, 5 internal). A failed result with no error is 5.
    """
    if result.ok:
        return EXIT_OK
    for failure in result.errors:
        return failure.exit_code
    return EXIT_INTERNAL
