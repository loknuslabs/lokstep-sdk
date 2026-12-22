"""``lokstep-runtime`` command line: ``hash`` (CI), ``verify`` (integrity only) and ``validate``
(full startup validation, design §10).

``validate`` checks once and exits with ``exit_code_for`` (0 ok, 2 integrity, 3 licensing,
4 manifest/config, 5 internal). It never starts the revalidator: the process is short-lived, so
``--no-revalidate`` is the default (the flag is accepted for clarity). Long-running processes get
periodic revalidation from ``lokstep_runtime.django.guard()``, which runs the same orchestrator
in-process.

Without ``--django`` the installation store is a ``FileInstallationStore`` at
``$LOKSTEP_INSTALLATION_FILE`` (default ``/app/runtime/lokstep-installation.json``, a directory).
With ``--django`` it comes from ``lokstep_runtime.django.cli:store_factory``, which the
orchestrator calls only when licensing runs, after integrity has passed: only then is Django set
up, the verified app root put on ``sys.path`` and ``migrate lokstep_runtime`` run. The app's own
migrations are never run.

Run it as ``python -I -B -m lokstep_runtime validate`` (or ``python -I -B "$(command -v
lokstep-runtime)" validate``): rulings R28/R53 refuse to start when the interpreter, or the
environment the server will inherit, can import code from outside the protected tree.
"""

from __future__ import annotations

import argparse
import importlib
import logging
import os
import sys
from collections.abc import Callable, Mapping
from pathlib import Path

from lokstep_runtime import __version__, _testing, ci
from lokstep_runtime.errors import EXIT_CONFIG, EXIT_INTERNAL, EXIT_OK, ValidationFailure
from lokstep_runtime.installation import FileInstallationStore, InstallationStore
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
INSTALLATION_FILE_ENV_VAR = "LOKSTEP_INSTALLATION_FILE"
DEFAULT_INSTALLATION_FILE = "/app/runtime/lokstep-installation.json"
# store_factory(env, *, config_path) -> Callable[[], InstallationStore] (the Django adapter).
DJANGO_STORE_FACTORY = "lokstep_runtime.django.cli:store_factory"
# How long ``validate`` waits for the background update check before exiting. Its outcome never
# changes the exit code.
CLI_UPDATE_CHECK_WAIT_SECONDS = 3.0

StoreFactory = Callable[[], InstallationStore]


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
        help="check integrity only, with no network and no licensing",
    )

    validate_parser = commands.add_parser(
        "validate",
        help="validate this build once: manifests, code paths, integrity, licensing, updates",
    )
    validate_parser.add_argument("--dir", default=DEFAULT_MANIFEST_DIR, help="manifest directory")
    validate_parser.add_argument("--config", default=DEFAULT_CONFIG, help="path to lokstep.toml")
    validate_parser.add_argument(
        "--django",
        action="store_true",
        help="keep the installation ID in the Django database (lokstep_runtime.django)",
    )
    validate_parser.add_argument(
        "--no-revalidate",
        action="store_true",
        help="the default: validate checks once; long-running processes revalidate via guard()",
    )
    ci.add_parsers(commands)
    return parser


class UsageError(Exception):
    """A usage problem (exit 4), e.g. ``--django`` without the adapter or its settings module."""


_UsageError = UsageError


def file_store_factory(env: Mapping[str, str]) -> StoreFactory:
    """The ``validate`` CLI's default store (ruling R4), opened only when licensing runs."""
    # An empty value means "unset": never the current directory.
    path = Path(env.get(INSTALLATION_FILE_ENV_VAR) or DEFAULT_INSTALLATION_FILE)
    return lambda: FileInstallationStore(path)


def django_store_factory(env: Mapping[str, str], config_path: Path | None = None) -> StoreFactory:
    """
    ``--django``: the store factory of the Django adapter (``lokstep_runtime.django.cli``). It
    sets Django up, runs ``migrate lokstep_runtime`` and opens the database store only when the
    orchestrator calls it, which is after integrity passed (design §10).
    """
    module_name, _, attribute = DJANGO_STORE_FACTORY.partition(":")
    try:
        factory = getattr(importlib.import_module(module_name), attribute)
    except (ImportError, AttributeError):
        raise _UsageError(
            f"--django needs Django and the Django adapter ({DJANGO_STORE_FACTORY}); install "
            "loknuslabs-lokstep-runtime[django]"
        ) from None
    return factory(env, config_path=config_path)


class _OneLine(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        text = super().format(record).replace("\r", " ").replace("\n", " ")
        return text.encode("ascii", "backslashreplace").decode("ascii")


# The validate CLI's stderr handler while it runs (for reattach_cli_log_handler).
_cli_log_handler: logging.Handler | None = None


def reattach_cli_log_handler() -> None:
    """
    Put the running ``validate`` CLI's stderr handler back on the ``lokstep_runtime`` logger.
    ``django.setup()`` applies the project's ``LOGGING``, which may disable that logger, replace
    its handlers or raise its level; the CLI's refusal lines must still reach stderr. No-op
    outside the CLI.
    """
    handler = _cli_log_handler
    if handler is None:
        return
    logger = logging.getLogger("lokstep_runtime")
    logger.disabled = False
    if handler not in logger.handlers:
        logger.addHandler(handler)
    logger.propagate = False
    if logger.getEffectiveLevel() > logging.INFO:
        logger.setLevel(logging.INFO)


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


def _validate(args: argparse.Namespace) -> int:
    # Imported here: ``hash`` and ``verify`` need neither licensing nor the update check.
    from lokstep_runtime.startup import RuntimeConfig, exit_code_for, validate

    env = os.environ
    if args.django:
        factory = django_store_factory(env, Path(args.config))
    else:
        factory = file_store_factory(env)
    config = RuntimeConfig(
        manifest_dir=Path(args.dir),
        config_path=Path(args.config),
        store=factory,
        keyring=_keyring(),
        env=env,
    )
    logger = logging.getLogger("lokstep_runtime")
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(_OneLine("%(levelname)s %(message)s"))
    previous_level, previous_propagate = logger.level, logger.propagate
    logger.addHandler(handler)
    # The CLI owns stderr: one line per record, even when the root logger has a handler too.
    logger.propagate = False
    if logger.getEffectiveLevel() > logging.INFO:
        logger.setLevel(logging.INFO)
    global _cli_log_handler
    _cli_log_handler = handler
    try:
        result = validate(config, start_revalidator=False)
        if result.update_check is not None:
            result.update_check.join(CLI_UPDATE_CHECK_WAIT_SECONDS)
    finally:
        _cli_log_handler = None
        logger.removeHandler(handler)
        logger.setLevel(previous_level)
        logger.propagate = previous_propagate
    return exit_code_for(result)


def _fail(code: str, detail: str) -> None:
    line = f"lokstep-runtime: {code}: {detail}".replace("\r", " ").replace("\n", " ")
    print(line.encode("ascii", "backslashreplace").decode("ascii"), file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handler = {"hash": _hash, "verify": _verify, "validate": _validate}.get(args.command)
    if args.command in ci.HANDLERS:
        handler = lambda a: ci.run(a, _keyring)  # noqa: E731
    if handler is None:
        parser.print_help(sys.stderr)
        # Exit 4 (manifest/config): there is nothing to run without a subcommand.
        return EXIT_CONFIG
    try:
        return handler(args)
    except ValidationFailure as failure:
        _fail(failure.code.value, failure.detail)
        return failure.exit_code
    except ci.CIError as error:
        _fail(error.code, error.detail)
        return ci.EXIT_CI_FAILURE
    except HashError as error:
        _fail("HASH_FAILED", str(error))
        return EXIT_INTERNAL
    except _UsageError as error:
        _fail("USAGE", str(error))
        return EXIT_CONFIG
    except Exception as error:  # expected failures never print a traceback
        _fail("INTERNAL_ERROR", f"{type(error).__name__}: {error}")
        return EXIT_INTERNAL


if __name__ == "__main__":
    sys.exit(main())
