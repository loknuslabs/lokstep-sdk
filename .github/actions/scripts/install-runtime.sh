#!/usr/bin/env bash
# Installs lokstep-runtime into a private venv and prints its bin directory on stdout.
#
# - RUNTIME_VERSION unset: install the package from this repository at the ref the action was
#   pinned to (the action and the runtime always match). Set: install that exact PyPI version.
# - Dependencies come from runtime-requirements.txt only (pip --require-hashes); pip itself is
#   not upgraded. The package is then installed with --no-deps, so nothing else is resolved.
# - The venv directory is keyed on this script's resolved location (which contains the action's
#   ref), RUNTIME_VERSION and the lock file, so two actions at different refs, or with different
#   versions, never share an install. An existing venv is reused only when
#   `lokstep-runtime --version` reports the expected version; otherwise it is rebuilt.
# - Run it in a step with NO secrets in its environment.
#
# LOKSTEP_INSTALL_DRY_RUN=1 prints "<venv dir> reuse|install" and exits (used by the tests).
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
runtime_dir="$here/../../../packages/python-runtime"
lock="$here/runtime-requirements.txt"
version="${RUNTIME_VERSION:-}"

if [ -n "$version" ]; then
  expected="$version"
else
  expected="$(python3 -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb"))["project"]["version"])' "$runtime_dir/pyproject.toml")"
fi
key="$(printf '%s\n%s\n%s\n' "$here" "$version" "$(python3 -c 'import hashlib, sys; print(hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest())' "$lock")" \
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
  if [ -n "$version" ]; then
    "${pip[@]}" --no-deps "loknuslabs-lokstep-runtime==$version" >&2
  else
    "${pip[@]}" --no-deps --no-build-isolation "$runtime_dir" >&2
  fi
  installed="$("$venv/bin/lokstep-runtime" --version | awk '{print $NF}')"
  if [ "$installed" != "$expected" ]; then
    echo "::error::installed lokstep-runtime $installed, expected $expected" >&2
    exit 1
  fi
fi
echo "$venv/bin"
