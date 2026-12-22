"""``manage.py lokstep_validate``: ``lokstep-runtime validate --django`` for projects that prefer
``manage.py``.

It validates the same way and exits with the same code (0 ok, 2 integrity, 3 licensing,
4 manifest/config, 5 internal). One difference is inherent to ``manage.py``: Django, and so the
project's settings and apps, are imported *before* integrity is checked. Prefer
``python -I -m lokstep_runtime validate --django`` in the container entrypoint, which imports no
app code until integrity has passed.
"""

from __future__ import annotations

from django.core.management.base import BaseCommand

from lokstep_runtime import cli


class Command(BaseCommand):
    help = (
        "Validate this LokSTEP build (manifests, integrity, then `migrate lokstep_runtime` and "
        "licensing). Never runs the project's own migrations."
    )
    # Validation must not depend on (or run) the project's checks or pending migrations.
    requires_system_checks: list[str] = []
    requires_migrations_checks = False

    def add_arguments(self, parser) -> None:
        parser.add_argument("--dir", default=cli.DEFAULT_MANIFEST_DIR, help="manifest directory")
        parser.add_argument("--config", default=cli.DEFAULT_CONFIG, help="path to lokstep.toml")
        parser.add_argument(
            "--no-revalidate", action="store_true", help="the default: validate checks once"
        )

    def handle(self, *args, **options) -> None:
        code = cli.main(
            ["validate", "--django", "--dir", options["dir"], "--config", options["config"]]
        )
        if code:
            raise SystemExit(code)
