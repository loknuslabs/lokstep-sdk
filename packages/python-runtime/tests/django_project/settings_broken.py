"""LOGGING takes the runtime's logger, and an installed app does not exist (fix round 2, M2)."""

from django_project.settings_logging import *  # noqa: F403

INSTALLED_APPS = [*INSTALLED_APPS, "lokstep_runtime_no_such_app"]  # noqa: F405
