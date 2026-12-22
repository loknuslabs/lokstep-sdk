"""One process start of a sealed e2e "image": run by ``<image-venv>/bin/python -I -B``.

Usage: ``validate_process.py <tree> <store-dir> [--now-offset-hours H]``. The license key comes
from ``LOKSTEP_LICENSE_KEY`` and the keyring override file from ``LOKSTEP_RUNTIME_KEYRING``, as
in a container. The override is honored only because this script sets the in-process
``lokstep_runtime._testing`` flag; no environment variable can. ``--now-offset-hours`` moves the
clock the grace rules use (the injected ``now``).

Prints one JSON line with the result on stdout (marker ``E2E_RESULT=``); runtime logs go to
stderr. Exits with the runtime's exit code for the result (0, 2, 3, 4, 5).
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import timedelta
from pathlib import Path

from lokstep_runtime import _testing
from lokstep_runtime.installation import FileInstallationStore
from lokstep_runtime.licensing.client import utc_now
from lokstep_runtime.startup import RuntimeConfig, exit_code_for, validate


def _time(value):
    return None if value is None else value.strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("tree")
    parser.add_argument("store")
    parser.add_argument("--now-offset-hours", type=float, default=0.0)
    args = parser.parse_args()
    tree = Path(args.tree)

    logging.basicConfig(stream=sys.stderr, level=logging.INFO, format="%(levelname)s %(message)s")
    offset = timedelta(hours=args.now_offset_hours)
    options = {"now": (lambda: utc_now() + offset)} if offset else {}

    with _testing.allow_keyring_override():
        config = RuntimeConfig(
            manifest_dir=tree / "lokstep",
            config_path=tree / "lokstep.toml",
            store=FileInstallationStore(args.store),
            **options,
        )
        result = validate(config, start_revalidator=False)
    if result.update_check is not None:
        result.update_check.join(15)

    license_result = result.license
    out = {
        "ok": result.ok,
        "exit_code": exit_code_for(result),
        "errors": [{"code": e.code.value, "detail": e.detail} for e in result.errors],
        "build": result.build,
        "policy": result.policy,
        "update_check_started": result.update_check is not None,
        "update_check_finished": result.update_check is not None
        and not result.update_check.is_alive(),
        "license": None
        if license_result is None
        else {
            "valid": license_result.valid,
            "code": license_result.code.value if license_result.code else None,
            "unreachable": license_result.unreachable,
            "issued_at": _time(license_result.issued_at),
            "grace_until": _time(license_result.grace_until),
        },
    }
    print("E2E_RESULT=" + json.dumps(out), flush=True)
    return out["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
