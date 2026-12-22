"""The app's own model: ``validate --django`` must never apply its migration."""

from django.db import models


class Widget(models.Model):
    name = models.CharField(max_length=40)
