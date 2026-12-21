"""Process-global validation state: ``is_validated()`` (design §10, "mark the process validated").

Kept in its own dependency-free module so the orchestrator, the revalidator and the Django guard
(Task 17) share one flag without import cycles.
"""

from __future__ import annotations

import os
import threading

__all__ = ["is_validated", "set_validated"]

_lock = threading.Lock()
_validated = False


def _reinit_after_fork() -> None:
    # Another thread may have held the lock when the process forked: the child gets a fresh one.
    # The validated flag itself is inherited (the Django guard's fork handling relies on it).
    global _lock
    _lock = threading.Lock()


os.register_at_fork(after_in_child=_reinit_after_fork)


def is_validated() -> bool:
    """True once ``startup.validate()`` succeeded in this process and nothing revoked it since."""
    return _validated


def set_validated(value: bool) -> None:
    global _validated
    with _lock:
        _validated = bool(value)
