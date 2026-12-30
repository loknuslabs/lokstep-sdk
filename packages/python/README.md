# loknuslabs-lokstep-sdk

Official LokSTEP SDK for Python 3.11+. Django is not required.

The distribution is named `loknuslabs-lokstep-sdk`. You still import it as `lokstep`.

## Install

From PyPI:

```bash
pip install loknuslabs-lokstep-sdk
```

The same wheel is also on GitHub Packages as `ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-sdk`. GitHub Packages has no PyPI index, so install the wheel from that package:

```bash
oras pull ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-sdk:0.4.0
pip install loknuslabs_lokstep_sdk-0.4.0-py3-none-any.whl
```

A private package requires `read:packages`. Log in before pulling:

```bash
oras login ghcr.io -u YOUR_GITHUB_USERNAME
```

## Start

```python
from lokstep import LokSTEP

with LokSTEP(
    "your-application-id",
    base_url="https://api.lokstep.net",
    api_key="your-api-key",
    timeout=10000,
) as lokstep:
    testimonials = lokstep.public.testimonials.list()
```

`timeout` and `retry_base_delay_ms` are milliseconds. `retries=0` disables retries. Only `GET` and `HEAD` are retried. `cache=True` stores `GET` responses that include `Cache-Control: max-age`.

Per-application registration: the application administrator sets registration to `private` (closed), `beta` (invitation required) or `public` (open) in LokSTEP, so your app never needs a code change to open up. Call `registration.status()` first to hide or replace your signup form, then `registration.register(email=..., password=..., first_name=..., last_name=..., invitation_token=...)`. Registration is always sent without credentials and scoped to `application_id`. A private application raises `RegistrationClosedError` (`registration_mode`, `code == "registration_closed"`). Free trials are separate: they depend only on the app's license rules. A beta application only registers callers who pass the `invitation_token` from their invitation email; every other beta caller gets the same acknowledgement as a success, so rely on `status()` to tell users the beta is invite-only. The mode only protects registration flows that declare the application, so keep checking access (license or beta membership) in your own app for hard enforcement.

Public calls do not send credentials. `api_key` is sent as `Authorization: Api-Key ...` and is preferred over `access_token`. Authenticated modules are `licensing`, `builds`, `payments`, `beta`, `feedback`, `analytics`, `audit`, and `app_members`. `registration` is anonymous. `lokstep.raw` is the generated client.

Application admins read `audit.for_app()`; organization owners and admins read `audit.for_organization()`; staff read `audit.platform()`. `app_members.grant(email=..., role=...)` sends an invitation, and the person gets the role when they accept. It always returns the same acknowledgement, whether or not the address has an account. `app_members.entitlements()` returns the signed-in user's effective application roles and capabilities.

`pricing`, `features`, and `announcements` raise `LokSTEPError` with code `unsupported`. `public.downloads.list()` returns the newest stable build per component and platform and `public.changelog.list()` the whole stable release history with release notes; both accept `component`, `platform`, `page`, and `page_size`.

Licensing without a payment (org owners and admins): `licensing.issue(...)` and `licensing.issue_bulk(recipients=... | count=..., license_type=...)`. A signed-in user can `licensing.start_trial()` when the app offers a free trial and `licensing.claim(key)` for a key issued to their email. Owners manage trial settings with `licensing.get_rules()` and `licensing.update_rules(allow_free_trial=..., trial_days=...)`. `builds.update_release_notes(version_number=..., component=..., release_notes=...)` rewrites the notes of every platform build of a version. The HTTP stack is `httpx2`, which is what the generated client uses.

Pass `transport` to replace the underlying sync transport, or `http_client` to replace the `httpx2.Client` entirely.

## Errors

`LokSTEPError` exposes `status`, `code`, `request_id`, `retryable`, and the exception message. Stack traces from the response body are not included.

## Build

```bash
pip install -e ".[dev]"
ruff check src/lokstep tests
pytest
python -m build
```
