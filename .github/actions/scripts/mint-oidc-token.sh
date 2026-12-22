#!/usr/bin/env bash
# Mints a FRESH GitHub OIDC token (they are single use) into the file named by $1 (mode 0600) and
# masks it. Needs `permissions: id-token: write`. Environment: AUDIENCE (required), LOKSTEP_PYTHON
# (the venv python, to normalize a bare-origin audience with the runtime's origin_of).
# The request token travels to curl on stdin (--config -), never on its command line, and the
# OIDC token is never printed except through ::add-mask::, which the runner redacts.
# Callers must install `trap 'rm -f "$token_file"' EXIT` BEFORE calling this script.
set -euo pipefail
out="$1"
if [ -z "${ACTIONS_ID_TOKEN_REQUEST_URL:-}" ] || [ -z "${ACTIONS_ID_TOKEN_REQUEST_TOKEN:-}" ]; then
  echo "::error::no OIDC token available: add 'permissions: id-token: write' to the job, or pass ci_key" >&2
  exit 1
fi
: "${AUDIENCE:?AUDIENCE is required}"
python="${LOKSTEP_PYTHON:-python3}"
audience="$("$python" -c '
import sys
import urllib.parse

audience = sys.argv[1]
try:
    from lokstep_runtime.manifest.keyring import origin_of

    parts = urllib.parse.urlsplit(audience)
    if parts.path in ("", "/"):
        audience = origin_of(audience)
except Exception:  # not a bare http(s) origin: use it as given
    pass
print(urllib.parse.quote(audience, safe=""))
' "$AUDIENCE")"
umask 077
response="$(printf 'header = "Authorization: bearer %s"\nurl = "%s&audience=%s"\n' \
  "$ACTIONS_ID_TOKEN_REQUEST_TOKEN" "$ACTIONS_ID_TOKEN_REQUEST_URL" "$audience" \
  | curl --silent --show-error --fail --max-time 30 --config -)"
token="$(printf '%s' "$response" | "$python" -c '
import json
import sys

value = json.load(sys.stdin).get("value")
if not isinstance(value, str) or not value or any(c in value for c in "\r\n"):
    sys.exit(1)
print(value)
')" || { echo "::error::the OIDC token request returned no usable token" >&2; exit 1; }
echo "::add-mask::${token}"
printf '%s' "$token" > "$out"
