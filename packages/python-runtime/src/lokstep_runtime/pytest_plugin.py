"""pytest plugin (``pytest11: lokstep_runtime``; design D11 and §10).

pytest loads this module automatically wherever ``lokstep-runtime`` is installed (or with
``-p lokstep_runtime.pytest_plugin`` when plugin autoloading is off). When pytest configures it,
for the test process only:

- ``startup.validate()`` and Task 17's ``guard()`` become no-ops that succeed without any I/O, so an
  app's test suite needs neither a sealed image nor a license;
- ``_testing.ALLOW_KEYRING_OVERRIDE`` is set, so tests may point ``LOKSTEP_RUNTIME_KEYRING`` at a
  throwaway root (ruling R25);
- ``LOKSTEP_RUNTIME_DISABLED_FOR_TESTS=1`` is exported, for the app's own code to read.

The bypass is an in-process flag that only this hook sets, and it holds only while ``_pytest`` is
imported (``_testing.validation_disabled()``). No environment variable, including
``LOKSTEP_RUNTIME_DISABLED_FOR_TESTS``, can switch validation off in a production process, and
importing this module does nothing: only pytest calling ``pytest_configure`` does. Opt out with
``-p no:lokstep_runtime``.
"""

from __future__ import annotations

import os

from lokstep_runtime import _testing

DISABLED_ENV_VAR = "LOKSTEP_RUNTIME_DISABLED_FOR_TESTS"

_saved: dict[str, object] = {}


def pytest_configure(config) -> None:
    _saved.update(
        validation=_testing.VALIDATION_DISABLED_FOR_TESTS,
        keyring=_testing.ALLOW_KEYRING_OVERRIDE,
        env=os.environ.get(DISABLED_ENV_VAR),
    )
    _testing.VALIDATION_DISABLED_FOR_TESTS = True
    _testing.ALLOW_KEYRING_OVERRIDE = True
    os.environ[DISABLED_ENV_VAR] = "1"


def pytest_unconfigure(config) -> None:
    if not _saved:
        return
    _testing.VALIDATION_DISABLED_FOR_TESTS = bool(_saved["validation"])
    _testing.ALLOW_KEYRING_OVERRIDE = bool(_saved["keyring"])
    if _saved["env"] is None:
        os.environ.pop(DISABLED_ENV_VAR, None)
    else:
        os.environ[DISABLED_ENV_VAR] = str(_saved["env"])
    _saved.clear()
