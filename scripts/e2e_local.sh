#!/usr/bin/env bash
# Local cross-process e2e for build enforcement: the real LokSTEP backend (manage.py runserver on
# 127.0.0.1, throwaway SQLite DB and keys) and the real lokstep-runtime (CLI + validate) over HTTP.
# No Docker, no network beyond loopback. See packages/python-runtime/tests/e2e_local/.
#
#   LOKSTEP_E2E_BACKEND_DIR     lokstep-services checkout with configuration/e2e_settings.py
#                               (default: ../lokstep-services next to this repo)
#   LOKSTEP_E2E_BACKEND_PYTHON  that checkout's interpreter (default: $BACKEND_DIR/venv/bin/python)
#   LOKSTEP_E2E_RUNTIME_PYTHON  the runtime's interpreter
#                               (default: packages/python-runtime/.venv/bin/python)
#   LOKSTEP_E2E_TMP             parent of the run directory (default: the system temp dir)
#   LOKSTEP_E2E_KEEP=1          keep the run directory (DB, server log, trees) afterwards
#
# Extra arguments go to pytest, e.g. scripts/e2e_local.sh -k grace
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUNTIME_DIR="$ROOT/packages/python-runtime"

export LOKSTEP_E2E_BACKEND_DIR="${LOKSTEP_E2E_BACKEND_DIR:-$(cd "$ROOT/.." && pwd)/lokstep-services}"
export LOKSTEP_E2E_BACKEND_PYTHON="${LOKSTEP_E2E_BACKEND_PYTHON:-$LOKSTEP_E2E_BACKEND_DIR/venv/bin/python}"
RUNTIME_PYTHON="${LOKSTEP_E2E_RUNTIME_PYTHON:-$RUNTIME_DIR/.venv/bin/python}"

for path in "$LOKSTEP_E2E_BACKEND_DIR/manage.py" "$LOKSTEP_E2E_BACKEND_DIR/configuration/e2e_settings.py"; do
  [[ -f "$path" ]] || { echo "e2e_local: missing $path (set LOKSTEP_E2E_BACKEND_DIR)" >&2; exit 2; }
done
for python in "$LOKSTEP_E2E_BACKEND_PYTHON" "$RUNTIME_PYTHON"; do
  [[ -x "$python" ]] || { echo "e2e_local: no interpreter at $python" >&2; exit 2; }
done

export LOKSTEP_E2E_LOCAL=1
export PYTHONDONTWRITEBYTECODE=1
cd "$RUNTIME_DIR"
exec "$RUNTIME_PYTHON" -B -m pytest tests/e2e_local -v -p no:cacheprovider -rA "$@"
