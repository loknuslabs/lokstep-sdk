"""``lokstep-runtime`` command line: ``hash`` (CI) and ``verify`` (integrity)."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from lokstep_runtime import __version__, _testing
from lokstep_runtime.errors import EXIT_CONFIG, EXIT_INTERNAL, EXIT_OK, ValidationFailure
from lokstep_runtime.integrity import (
    HashError,
    build_checksum_document,
    load_config,
    verify_integrity,
)
from lokstep_runtime.manifest import (
    Keyring,
    canonicalize,
    load_checksum_manifest,
    load_keyring,
    load_runtime_manifest,
)

DEFAULT_CONFIG = "/app/lokstep.toml"
DEFAULT_MANIFEST_DIR = "/app/lokstep"


class _Parser(argparse.ArgumentParser):
    def error(self, message: str):
        # argparse exits 2, which here means "integrity failure": usage errors are exit 4.
        self.print_usage(sys.stderr)
        print(f"lokstep-runtime: usage: {message}", file=sys.stderr)
        raise SystemExit(EXIT_CONFIG)


def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="lokstep-runtime",
        description="Verify LokSTEP build manifests, protected files and licenses.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", parser_class=_Parser)

    hash_parser = commands.add_parser(
        "hash", help="print the canonical checksum body (include, exclude, files) for CI"
    )
    hash_parser.add_argument("--config", default=DEFAULT_CONFIG, help="path to lokstep.toml")

    verify_parser = commands.add_parser(
        "verify", help="verify the signed manifests and the protected tree"
    )
    verify_parser.add_argument("--dir", default=DEFAULT_MANIFEST_DIR, help="manifest directory")
    verify_parser.add_argument("--config", default=DEFAULT_CONFIG, help="path to lokstep.toml")
    verify_parser.add_argument(
        "--offline-integrity",
        action="store_true",
        help="check integrity only, with no network (the only mode so far)",
    )
    return parser


def _keyring() -> Keyring:
    """
    The keyring to trust. ``LOKSTEP_RUNTIME_KEYRING`` extends the production roots only while
    the in-process ``_testing.ALLOW_KEYRING_OVERRIDE`` flag is set (tests; Task 16's pytest
    plugin). No environment variable can enable it, and dev mode validates against production.
    """
    return load_keyring(os.environ.get("LOKSTEP_RUNTIME_KEYRING"), _testing.ALLOW_KEYRING_OVERRIDE)


def _hash(args: argparse.Namespace) -> int:
    config = load_config(Path(args.config))
    sys.stdout.buffer.write(canonicalize(build_checksum_document(config)))
    sys.stdout.buffer.flush()
    return EXIT_OK


def _verify(args: argparse.Namespace) -> int:
    config = load_config(Path(args.config))
    keyring = _keyring()
    runtime = load_runtime_manifest(args.dir, keyring, config.app_id)
    checksums = load_checksum_manifest(args.dir, keyring, runtime)
    verify_integrity(config, runtime, checksums)
    return EXIT_OK


def _fail(code: str, detail: str) -> None:
    line = f"lokstep-runtime: {code}: {detail}".replace("\r", " ").replace("\n", " ")
    print(line.encode("ascii", "backslashreplace").decode("ascii"), file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler = {"hash": _hash, "verify": _verify}.get(args.command)
    if handler is None:
        parser.print_help(sys.stderr)
        # Exit 4 (manifest/config): there is nothing to run without a subcommand.
        return EXIT_CONFIG
    try:
        return handler(args)
    except ValidationFailure as failure:
        _fail(failure.code.value, failure.detail)
        return failure.exit_code
    except HashError as error:
        _fail("HASH_FAILED", str(error))
        return EXIT_INTERNAL
    except Exception as error:  # expected failures never print a traceback
        _fail("INTERNAL_ERROR", f"{type(error).__name__}: {error}")
        return EXIT_INTERNAL


if __name__ == "__main__":
    sys.exit(main())
