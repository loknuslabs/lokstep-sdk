"""In-process switches for tests. Never driven by environment variables.

``ALLOW_KEYRING_OVERRIDE`` lets ``LOKSTEP_RUNTIME_KEYRING`` extend the production roots. Only code
running in the same process can set it (the test suite and, in Task 16, the pytest plugin), so
someone who merely controls a container's environment cannot trust their own root.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

ALLOW_KEYRING_OVERRIDE = False


@contextmanager
def allow_keyring_override() -> Iterator[None]:
    global ALLOW_KEYRING_OVERRIDE
    previous = ALLOW_KEYRING_OVERRIDE
    ALLOW_KEYRING_OVERRIDE = True
    try:
        yield
    finally:
        ALLOW_KEYRING_OVERRIDE = previous
