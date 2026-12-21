#!/usr/bin/env bash
# Installs lokstep-runtime into a private venv and prints its bin directory on stdout.
# RUNTIME_VERSION unset: install the package from this repository at the ref the action was
# pinned to (reproducible: the action and the runtime always match). Set: install that exact
# PyPI version (loknuslabs-lokstep-runtime==RUNTIME_VERSION).
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
venv="${RUNNER_TEMP:-/tmp}/lokstep-runtime-venv"
if [ ! -x "$venv/bin/lokstep-runtime" ]; then
  python3 -m venv "$venv" >&2
  "$venv/bin/python" -m pip install --quiet --disable-pip-version-check --upgrade pip >&2
  if [ -n "${RUNTIME_VERSION:-}" ]; then
    "$venv/bin/python" -m pip install --quiet --disable-pip-version-check \
      "loknuslabs-lokstep-runtime==${RUNTIME_VERSION}" >&2
  else
    "$venv/bin/python" -m pip install --quiet --disable-pip-version-check \
      "$here/../../../packages/python-runtime" >&2
  fi
fi
echo "$venv/bin"
