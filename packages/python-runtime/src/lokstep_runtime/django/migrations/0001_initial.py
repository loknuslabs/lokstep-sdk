# The installation store table (lokstep_runtime.django.models.Installation).

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Installation",
            fields=[
                (
                    "id",
                    models.PositiveSmallIntegerField(
                        default=1, editable=False, primary_key=True, serialize=False
                    ),
                ),
                ("installation_id", models.CharField(max_length=64, unique=True)),
                ("last_envelope", models.TextField(blank=True, null=True)),
                (
                    "last_envelope_received_at",
                    models.DateTimeField(blank=True, null=True),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "verbose_name": "LokSTEP installation",
                "db_table": "lokstep_runtime_installation",
            },
        ),
    ]
