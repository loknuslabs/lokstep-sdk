#!/usr/bin/env bash
# set-output.sh NAME VALUE: append NAME=VALUE to $GITHUB_OUTPUT; refuses line breaks in either.
set -euo pipefail
case "$1$2" in
  *$'\n'* | *$'\r'*) echo "::error::refusing to write an output containing a line break" >&2; exit 1 ;;
esac
printf '%s=%s\n' "$1" "$2" >> "$GITHUB_OUTPUT"
