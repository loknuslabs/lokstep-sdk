#!/usr/bin/env bash
# Mints a FRESH GitHub OIDC token (they are single use) into the file named by $1 (mode 0600) and
# masks it. Needs `permissions: id-token: write`. The token is never printed except through
# ::add-mask::, which the runner redacts. Usage: mint-oidc-token.sh <outfile> (AUDIENCE in env).
set -euo pipefail
out="$1"
if [ -z "${ACTIONS_ID_TOKEN_REQUEST_URL:-}" ] || [ -z "${ACTIONS_ID_TOKEN_REQUEST_TOKEN:-}" ]; then
  echo "::error::no OIDC token available: add 'permissions: id-token: write' to the job, or pass ci_key" >&2
  exit 1
fi
: "${AUDIENCE:?AUDIENCE is required}"
encoded="$(python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$AUDIENCE")"
umask 077
response="$(curl --silent --show-error --fail --max-time 30 \
  -H "Authorization: bearer ${ACTIONS_ID_TOKEN_REQUEST_TOKEN}" \
  "${ACTIONS_ID_TOKEN_REQUEST_URL}&audience=${encoded}")"
token="$(printf '%s' "$response" | python3 -c 'import json, sys; print(json.load(sys.stdin)["value"])')"
if [ -z "$token" ]; then
  echo "::error::the OIDC token request returned no token" >&2
  exit 1
fi
echo "::add-mask::${token}"
printf '%s' "$token" > "$out"
