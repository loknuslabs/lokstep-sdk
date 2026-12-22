"""The app config: ``INSTALLED_APPS += ["lokstep_runtime.django"]`` (label ``lokstep_runtime``)."""

from django.apps import AppConfig


class LokstepRuntimeConfig(AppConfig):
    name = "lokstep_runtime.django"
    label = "lokstep_runtime"
    verbose_name = "LokSTEP runtime"
    default_auto_field = "django.db.models.AutoField"
    # Deliberately no ready(): validation runs from guard() and the validate CLI (design §10),
    # never from app loading or middleware.
