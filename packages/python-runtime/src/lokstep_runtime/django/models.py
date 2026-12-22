"""The installation store's table: one row per deployment, shared by every replica."""

from django.db import models

SINGLETON_ID = 1


class Installation(models.Model):
    """
    The deployment's installation ID and last signed license response (``DjangoInstallationStore``).

    A singleton: the primary key is always ``SINGLETON_ID``, so two replicas inserting at once
    collide on the key and the loser reads the winner's ID. ``last_envelope`` is the
    ``StoredEnvelope.to_json()`` text; ``last_envelope_received_at`` repeats its ``received_at`` for
    operators (the JSON is what the runtime reads).
    """

    id = models.PositiveSmallIntegerField(primary_key=True, default=SINGLETON_ID, editable=False)
    installation_id = models.CharField(max_length=64, unique=True)
    last_envelope = models.TextField(null=True, blank=True)
    last_envelope_received_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "lokstep_runtime_installation"
        verbose_name = "LokSTEP installation"

    def __str__(self) -> str:
        return self.installation_id
