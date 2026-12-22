"""The Django adapter (design §10): ``INSTALLED_APPS += ["lokstep_runtime.django"]``.

- ``guard()``: call in ``wsgi.py``/``asgi.py`` (and Celery ``worker_init``). It validates the build
  in-process, starts the license revalidator and raises ``SystemExit(exit_code)`` on a refusal.
- ``post_fork(server, worker)``: gunicorn's ``post_fork`` hook; ``celery_worker_init`` and
  ``celery_worker_process_init`` for Celery's ``worker_init`` and ``worker_process_init`` signals.
- ``DjangoInstallationStore``: the installation store in the app database (one row, shared by
  every replica).
- ``lokstep-runtime validate --django`` (or ``manage.py lokstep_validate``): the container
  entrypoint step, before the app's own migrations.

Importing this package does not touch the database or the app registry, and the core
``lokstep_runtime`` package never imports Django.
"""

from __future__ import annotations

from typing import Any

# Bound here (not lazily) so the names stay the functions even though ``guard`` is also the name
# of a submodule: importing a submodule rebinds the package attribute only on its first import.
from lokstep_runtime.django.guard import (
    celery_worker_init,
    celery_worker_process_init,
    guard,
    post_fork,
)

__all__ = [
    "DjangoInstallationStore",
    "celery_worker_init",
    "celery_worker_process_init",
    "guard",
    "post_fork",
]


def __getattr__(name: str) -> Any:
    # The store imports the model, which needs a ready app registry: import it on first use.
    if name == "DjangoInstallationStore":
        from lokstep_runtime.django.installation_store import DjangoInstallationStore

        return DjangoInstallationStore
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
