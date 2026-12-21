"""``lokstep-runtime`` command line. Subcommands are added by later tasks."""

from __future__ import annotations

import argparse
import sys

from lokstep_runtime import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lokstep-runtime",
        description="Verify LokSTEP build manifests, protected files and licenses.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help(sys.stderr)
    # Exit 4 (manifest/config): there is nothing to run without a subcommand.
    return 4


if __name__ == "__main__":
    sys.exit(main())
