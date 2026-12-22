"""Local cross-process e2e: the real LokSTEP backend and the real runtime over HTTP (no Docker).

Collected only when ``LOKSTEP_E2E_LOCAL=1`` (set by ``scripts/e2e_local.sh``), so the default
runtime suite never starts a server. Needs:

- ``LOKSTEP_E2E_BACKEND_DIR``: a lokstep-services checkout with ``configuration/e2e_settings.py``;
- ``LOKSTEP_E2E_BACKEND_PYTHON``: that checkout's interpreter (its own venv, used as is);
- ``LOKSTEP_E2E_TMP`` (optional): where run directories go (default: the system temp dir);
- ``LOKSTEP_E2E_KEEP=1`` (optional): keep the run directory (DB, server log) for inspection.
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

import pytest

ENABLED = os.environ.get("LOKSTEP_E2E_LOCAL") == "1"
collect_ignore_glob = [] if ENABLED else ["test_*.py"]

if ENABLED:
    # Nothing in this process writes bytecode into the run's trees (R24: an unexpected .pyc is a
    # protected-file failure), and the helper modules next to this file are importable.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).parent))


@pytest.fixture(scope="session")
def backend():
    from e2e_backend import LocalBackend

    backend_dir = os.environ.get("LOKSTEP_E2E_BACKEND_DIR")
    backend_python = os.environ.get("LOKSTEP_E2E_BACKEND_PYTHON")
    if not backend_dir or not backend_python:
        pytest.fail("set LOKSTEP_E2E_BACKEND_DIR and LOKSTEP_E2E_BACKEND_PYTHON")
    tmp_root = Path(os.environ.get("LOKSTEP_E2E_TMP") or tempfile.gettempdir())
    server = LocalBackend(Path(backend_dir), Path(backend_python), tmp_root)
    keep = os.environ.get("LOKSTEP_E2E_KEEP") == "1"
    try:
        server.migrate()
        server.start()
        server.seed_data()
        print(f"\n[e2e] backend {server.origin} pid={server.process.pid} run_dir={server.run_dir}")
        yield server
    finally:
        if keep:
            print(f"\n[e2e] keeping {server.run_dir}")
        server.cleanup(keep=keep)
