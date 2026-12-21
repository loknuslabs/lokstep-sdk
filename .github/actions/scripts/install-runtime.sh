#!/usr/bin/env bash
# Installs lokstep-runtime into a private venv and prints its bin directory on stdout.
#
# - The package is always installed from this repository at the commit the action was checked
#   out at (the build workflow checks the SDK out at its own job_workflow_sha, or at the immutable
#   actions_ref tag on the CI-key path), so the action and the runtime always match. There is no
#   PyPI mode: the runtime is not published there, and a by-name install is squattable
#   (dependency confusion) while this step's successors hold the CI credentials. RUNTIME_VERSION
#   is refused.
# - Dependencies come from runtime-requirements.txt only (pip --require-hashes); pip itself is
#   not upgraded. The package is then installed with --no-deps, so nothing else is resolved.
# - The venv directory is keyed on this script's resolved location (which contains the action's
#   ref) and the lock file, so two actions at different refs never share an install. An existing venv is reused only when
#   `lokstep-runtime --version` reports the expected version; otherwise it is rebuilt.
# - Run it in a step with NO secrets in its environment.
#
# LOKSTEP_INSTALL_DEBUG_ENV=1 prints whether the OIDC request variables are visible (tests).
# LOKSTEP_INSTALL_DRY_RUN=1 prints "<venv dir> reuse|install" and exits (used by the tests).
set -euo pipefail
# GitHub injects the OIDC request credentials into every step when `id-token: write` is set.
# This script runs pip, so re-exec without them (R42).
if [ -n "${ACTIONS_ID_TOKEN_REQUEST_TOKEN+x}" ] || [ -n "${ACTIONS_ID_TOKEN_REQUEST_URL+x}" ]; then
  exec env -u ACTIONS_ID_TOKEN_REQUEST_TOKEN -u ACTIONS_ID_TOKEN_REQUEST_URL bash "${BASH_SOURCE[0]}" "$@"
fi
if [ "${LOKSTEP_INSTALL_DEBUG_ENV:-}" = "1" ]; then
  echo "token=${ACTIONS_ID_TOKEN_REQUEST_TOKEN+set}" | sed 's/=$/=unset/'
  echo "url=${ACTIONS_ID_TOKEN_REQUEST_URL+set}" | sed 's/=$/=unset/'
  exit 0
fi
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
runtime_dir="$here/../../../packages/python-runtime"
lock="$here/runtime-requirements.txt"
if [ -n "${RUNTIME_VERSION:-}" ]; then
  echo "::error::RUNTIME_VERSION is no longer supported: lokstep-runtime is installed only from the SDK commit the action runs at" >&2
  exit 1
fi
expected="$(python3 -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb"))["project"]["version"])' "$runtime_dir/pyproject.toml")"
key="$(printf '%s\n%s\n' "$here" "$(python3 -c 'import hashlib, sys; print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())' "$lock")" \
  | python3 -c 'import hashlib, sys; print(hashlib.sha256(sys.stdin.buffer.read()).hexdigest()[:16])')"
venv="${RUNNER_TEMP:-/tmp}/lokstep-runtime-$key"

reuse=no
if [ -x "$venv/bin/lokstep-runtime" ]; then
  installed="$("$venv/bin/lokstep-runtime" --version 2>/dev/null | awk '{print $NF}' || true)"
  [ "$installed" = "$expected" ] && reuse=yes
fi

if [ "${LOKSTEP_INSTALL_DRY_RUN:-}" = "1" ]; then
  if [ "$reuse" = yes ]; then echo "$venv reuse"; else echo "$venv install"; fi
  exit 0
fi

if [ "$reuse" = no ]; then
  rm -rf "$venv"
  python3 -m venv "$venv" >&2
  pip=("$venv/bin/python" -m pip install --quiet --disable-pip-version-check)
  "${pip[@]}" --require-hashes --only-binary=:all: -r "$lock" >&2
  "${pip[@]}" --no-deps --no-build-isolation "$runtime_dir" >&2
  installed="$("$venv/bin/lokstep-runtime" --version | awk '{print $NF}')"
  if [ "$installed" != "$expected" ]; then
    echo "::error::installed lokstep-runtime $installed, expected $expected" >&2
    exit 1
  fi
fi
echo "$venv/bin"
