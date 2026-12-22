# Executed by the backend's ``manage.py shell -c`` (see e2e_backend.LocalBackend.seed_data), not by
# pytest. Creates throwaway e2e data and writes the identifiers and test credentials to
# $E2E_SEED_OUT inside the run directory. Every value here exists only in this run's SQLite file.
import json
import os
import secrets

from catalog.models.license_models import LicenseKey
from core.models.application_models import App
from core.models.organization_models import Organization
from core.models.user_models import User
from enforcement.models import PolicyNode
from enforcement.services.ci_key_service import BUILD_SCOPES, create_ci_key
from rest_framework_simplejwt.tokens import AccessToken

admin = User.objects.create_user(
    "e2e-admin@example.invalid", password=secrets.token_urlsafe(24), is_staff=True
)
holder = User.objects.create_user("e2e-holder@example.invalid", password=secrets.token_urlsafe(24))
organization = Organization.objects.create(name="E2E Org", owner=admin)
app = App.objects.create(organization=organization, name="E2E App", description="", is_active=True)

# The backend seeds the default policy tree when an app is created (enforcement.signals).
assert PolicyNode.objects.filter(app=app).count() == 4, list(PolicyNode.objects.filter(app=app))

_, ci_key = create_ci_key(
    app,
    actor=admin,
    scopes=list(BUILD_SCOPES),
    allowed_channels=["dev", "beta", "stable"],
    name="e2e-local",
)

LicenseType = LicenseKey.LicenseType
licenses = {}
for name, license_type in (
    ("dev_a", LicenseType.DEVELOPMENT),  # scenario A
    ("dev_revoke", LicenseType.DEVELOPMENT),  # build revocation
    ("beta_grace", LicenseType.BETA),  # startup grace (D18) on a beta build
    # Development keys are never limited by machine (LicenseKey.skips_activation_limit), so the
    # activation-limit checks use beta keys on a beta build.
    ("beta_two", LicenseType.BETA),  # two installations, limit 1
    ("beta_replicas", LicenseType.BETA),  # two replicas sharing one installation
):
    # max_activations is left unset: the live policy-tree value (D17, default 1) applies.
    key = LicenseKey.objects.create(app=app, user=holder, license_type=license_type, is_active=True)
    licenses[name] = str(key.key)

with open(os.environ["E2E_SEED_OUT"], "w", encoding="utf-8") as handle:
    json.dump(
        {
            "organization_id": str(organization.id),
            "app_id": str(app.id),
            "admin_token": str(AccessToken.for_user(admin)),
            "ci_key": ci_key,
            "licenses": licenses,
        },
        handle,
    )
os.chmod(os.environ["E2E_SEED_OUT"], 0o600)
