"""In-process switches for tests. Never driven by environment variables.

``ALLOW_KEYRING_OVERRIDE`` lets ``LOKSTEP_RUNTIME_KEYRING`` extend the production roots. Only code
running in the same process can set it (the test suite and, in Task 16, the pytest plugin), so
someone who merely controls a container's environment cannot trust their own root.

``DEV_MODE_API_ORIGIN`` replaces ``licensing.dev_mode.PRODUCTION_API_ORIGIN`` for dev-mode license
validation (ruling R25). Dev mode has no signed manifest to name an API, so the origin is built in;
tests point it at a stand-in with ``override_dev_mode_api_origin``.

``VALIDATION_DISABLED_FOR_TESTS`` is set only by ``lokstep_runtime.pytest_plugin`` when pytest
loads it (design D11, §10). ``validation_disabled()`` is true only while that flag is set *and*
``_pytest`` is imported, and then ``startup.validate()`` (and Task 17's ``guard()``) return at once
without any I/O. The ``LOKSTEP_RUNTIME_DISABLED_FOR_TESTS`` variable the plugin exports is
informational: no environment variable can switch validation off.
"""

from __future__ import annotations

import sys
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


DEV_MODE_API_ORIGIN: str | None = None


@contextmanager
def override_dev_mode_api_origin(origin: str) -> Iterator[None]:
    """Send dev-mode license validation to ``origin`` (a normalized origin) inside the block."""
    from lokstep_runtime.manifest.keyring import origin_of

    if origin_of(origin) != origin:
        raise ValueError(f"{origin!r} is not a normalized origin (expected {origin_of(origin)!r})")
    global DEV_MODE_API_ORIGIN
    previous = DEV_MODE_API_ORIGIN
    DEV_MODE_API_ORIGIN = origin
    try:
        yield
    finally:
        DEV_MODE_API_ORIGIN = previous


VALIDATION_DISABLED_FOR_TESTS = False


def validation_disabled() -> bool:
    """True only inside a pytest process that loaded ``lokstep_runtime.pytest_plugin``."""
    return VALIDATION_DISABLED_FOR_TESTS is True and "_pytest" in sys.modules
