"""The test project with a LOGGING that takes over the ``lokstep_runtime`` logger (fix round 1)."""

from django_project.settings import *  # noqa: F403

LOGGING = {
    "version": 1,
    "disable_existing_loggers": True,
    "handlers": {"null": {"class": "logging.NullHandler"}},
    "loggers": {"lokstep_runtime": {"handlers": ["null"], "level": "WARNING", "propagate": False}},
}
