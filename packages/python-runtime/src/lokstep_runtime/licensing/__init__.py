"""License validation (design D11, D13, D14, D18, §7.2): the signed-response client, startup grace,
periodic revalidation and dev mode."""

from lokstep_runtime.installation.store import InstallationStore, StoredEnvelope
from lokstep_runtime.licensing.client import (
    CLOCK_SKEW,
    MAX_RESPONSE_BYTES,
    REQUEST_TIMEOUT_SECONDS,
    LicenseClient,
    LicenseResult,
    utc_now,
    validate_with_grace,
)
from lokstep_runtime.licensing.dev_mode import (
    DEV_MODE_ENV_VAR,
    DEV_MODE_LICENSE_PATH,
    PRODUCTION_API_ORIGIN,
    dev_mode_api_origin,
    dev_mode_client,
    dev_mode_enabled,
    dev_mode_keyring,
)
from lokstep_runtime.licensing.envelope import (
    SIGNED_FAILURE_CODES,
    LicensePayload,
    mask_license_key,
    verify_license_response,
)
from lokstep_runtime.licensing.revalidator import Revalidator, default_on_failure

__all__ = [
    "CLOCK_SKEW",
    "DEV_MODE_ENV_VAR",
    "DEV_MODE_LICENSE_PATH",
    "MAX_RESPONSE_BYTES",
    "PRODUCTION_API_ORIGIN",
    "REQUEST_TIMEOUT_SECONDS",
    "SIGNED_FAILURE_CODES",
    "InstallationStore",
    "LicenseClient",
    "LicensePayload",
    "LicenseResult",
    "Revalidator",
    "StoredEnvelope",
    "default_on_failure",
    "dev_mode_api_origin",
    "dev_mode_client",
    "dev_mode_enabled",
    "dev_mode_keyring",
    "mask_license_key",
    "utc_now",
    "validate_with_grace",
    "verify_license_response",
]
