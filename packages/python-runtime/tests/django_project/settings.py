"""A minimal Django project for the adapter tests (SQLite files chosen by each test)."""

import os

SECRET_KEY = "lokstep-runtime-tests-only"
DEBUG = False
USE_TZ = True
INSTALLED_APPS = ["lokstep_runtime.django", "django_project.demo"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
# The tests point NAME at a file per test (``db_files`` fixture); subprocesses read the env.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("LOKSTEP_TEST_DB", ":memory:"),
        "OPTIONS": {"timeout": 30},
    },
    "other": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("LOKSTEP_TEST_DB_OTHER", ":memory:"),
        "OPTIONS": {"timeout": 30},
    },
}
