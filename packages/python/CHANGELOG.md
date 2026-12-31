# Changelog

## 1.8.0

- Regenerated from LokSTEP API 1.15.0, which publishes and assigns several beta tasks in one call:
  - `v1_beta_tasks_publish_several_create` publishes the listed tasks of an app, or all its drafts.
  - `v1_beta_tasks_assign_several_create` gives the listed or all published tasks to the listed or all testers, and says what was skipped and why.
  - A beta task can have `for_all_testers`: everyone who tests has it, also people who join later. It is missing while it is off.
- Existing calls stay the same.

## 1.7.0

- Regenerated from LokSTEP API 1.14.0, which adds two calls for install and update scripts. Neither needs a sign-in:
  - `v1_runtime_license_versions_create` checks a license key and lists the server and client versions it opens. It uses none of the key's machines.
  - `v1_runtime_license_release_create` gives an installation's machine back.
- Existing calls stay the same.

## 1.6.0

- New `public.blog.categories()` and `public.faq.categories()`, and `list(category=...)` for one of them, so your site can group posts and questions. Needs LokSTEP API 1.13.0.
- Regenerated from LokSTEP API 1.13.0, which adds:
  - categories for blog posts and FAQs
  - what waits for you and where your releases stand (`/user/home/`)
  - names, slugs, earlier slugs and modules in the entitlements (`details`)
  - changing the status, priority and assignee of tickets, requests and feedback
  - your own beta invitations, and inviting several testers with a result for each
  - compatibility pairs per app, and revoked builds with `status=revoked`
  - for staff the platform's totals and who accepted the terms
- Deleting something that others still need, such as an app with payments, now answers 409 (`still_in_use`).
- Beta invitations last 14 days instead of 7.
- A blog post or FAQ with a category has `category` with its id and name. Without one the field is missing.

## 1.5.0

- Regenerated from LokSTEP API 1.12.0. A license now needs two texts: LokSTEP's own terms and the app's. `current` is the next one to accept, and its new `app_name` says whose it is (empty for LokSTEP's).
- The public terms and your terms status take an optional `app`.
- `TermsVersion` needs `app_name`, so reading the terms with this version needs LokSTEP API 1.11.0.
- For apps with a captcha, the newsletter sign-up takes `captcha_token`: the answer of Cloudflare Turnstile. Without a good one LokSTEP answers 403.

## 1.4.0

- Regenerated from LokSTEP API 1.10.2, which adds organization invitations, your own invitations and changing your email address.
- Granting a role by email now always sends an invitation. The person gets the role when they accept.
- For the release notes of beta and dev builds, send `license_key` with the generated `v1_runtime_release_notes_create`. From API 1.10.2 they are empty without it.
- `token` of a beta invitation is always `None`. It is only in the invitation email.

## 1.3.0

- Regenerated from LokSTEP API 1.10.0, which adds the customer portal's lists, checkout, beta and terms.
- Needs LokSTEP API 1.10.0 or newer, because licenses and the registration status have new required fields.

## 1.2.0

- The default API address is now `https://api.lokstep.net`, where LokSTEP runs. If you set `base_url` to `https://api.lokstep.com`, change it.
- Regenerated from LokSTEP API 1.7.1. Reviews now include `publish_allowed`.

## 1.1.2

- No changes. Version bumped after the 1.1.1 release, as the version check requires.

## 1.1.1

- No changes. Version bumped after the 1.1.0 release, as the version check requires.

## 1.1.0

- Create operations are typed as the created object only, no longer as a page of results too.
- Regenerated from LokSTEP API 1.4.0.
- Feature requests, feedback items and support tickets take an `app`. Send it: without it, the submission does not appear in any application's lists.
- Response types now match what the API returns. `user` and `assigned_to` are objects, not numbers, and `tags` are objects with an id and a name. Related records such as `app` and `build` can be an id or an object, so they are `Any`.

## 1.0.0

- First 1.0.0 release. The TypeScript, Python and Java SDKs and `lokstep-runtime` now share this version. No changes to the Python SDK since 0.5.0; 0.5.1 was never published.

## 0.5.1

- No changes. Version bumped after the 0.5.0 release, as the version check requires.

## 0.5.0

- Regenerated from LokSTEP API 1.2.0. Breaking: `FinalizeBuildRequestRequest` now takes `checksum_manifest_sha256` and `file_count` instead of `files`, `include` and `exclude`, and `FinalizeBuildResponse` no longer has `checksum_manifest`. `FinalizeBuildRequestRequestFiles` and `FinalizeBuildResponseChecksumManifest` are removed.

## 0.4.2

- No changes. Version bumped after the 0.4.1 release, as the version check requires.

## 0.4.1

- No changes yet. Version bumped after the 0.4.0 release, as the version check requires.

## 0.4.0

- Published to PyPI (`pip install loknuslabs-lokstep-sdk`) as well as GitHub Packages.
- Regenerated for the build enforcement API (`/api/v1/runtime/license/validate/`, `/api/v1/runtime/versions/check/`, `/api/v1/ci/builds/...`, enforcement admin APIs).
- **Breaking:** removed `licensing.validate()`. `PATCH /api/v1/license/validate/` no longer exists; runtime license validation and version checks now belong to the separate `lokstep-runtime` package. The generated runtime operations stay reachable through the raw client.
- **Breaking:** `licensing.update_rules()` no longer accepts `max_activations` (removed from `LicenseRules`).
- Removed generated models for the old license validate, `version-upgrade-check`, `checksum_policy`, and `LicenseRules.max_activations`.

## 0.3.0

- New `audit` module: `audit.for_app()`, `audit.events()`, `audit.for_organization()`, and `audit.platform()` for scoped audit logs.
- New `app_members` module: grant, list, update and remove application roles, plus `app_members.entitlements()` for per-app role and capabilities.
- Regenerated for `ScopedLogEntry` audit endpoints and `AppMember` application roles.

## 0.2.0

- Renamed the distribution from `lokstep` to `loknuslabs-lokstep-sdk` (wheel `loknuslabs_lokstep_sdk-*.whl`, GitHub Packages path `ghcr.io/loknuslabs/lokstep-sdk/loknuslabs-lokstep-sdk`). The import name is still `lokstep`.
- `public.downloads` and `public.changelog` are implemented (`GET /api/v1/public/builds/`) instead of raising `unsupported`.
- New `licensing.issue`, `issue_bulk`, `start_trial`, `claim`, `get_rules`, and `update_rules`, and `builds.update_release_notes`.
- Regenerated for license types, unclaimed license keys, free-trial rules, beta program license issuing, and `PublicApp.free_trial_days`.
- Generation now keeps only the JSON request body and imports `Unset` where the generator forgot it, so operations with a required body import and send JSON.
- New `registration` module: `registration.status()` and `registration.register(email=..., password=..., invitation_token=...)` for per-application registration (`private`, `beta`, `public`). Registration is sent without credentials. A private application raises the new `RegistrationClosedError`.
- Regenerated for `App.registration_mode`, `PublicApp.registration_mode`, `GET /api/v1/public/apps/{app_id}/registration/`, and the `app` and `invitation_token` fields of `POST /api/v1/user/register/` (model `RegisterUserRequest`, was `UserRequest`).

Regenerated from the hardened API schema. Breaking changes in the generated clients:

- The duplicate simplejwt endpoints `/api/token` and `/api/token/refresh` are gone. Use `/api/auth/token` and `/api/auth/token/refresh` (`auth_token_*`).
- Newsletter subscription is double opt-in. `subscribe` returns `202` with a message, `confirm` (`POST .../confirm/`) takes the emailed `token`, and `unsubscribe` takes the signed `token` from the newsletter email instead of an email address.
- `PATCH /api/v1/license/validate/` answers every invalid license with `403` and one body (previously an unknown key returned `404`).
- Support attachments: `filename` and `content_type` are read-only and `file` links to the new authenticated `GET /api/v1/support-attachments/{id}/download/`.
- `v1_apps_notifications_deliveries_retrieve_2` is now `v1_apps_notifications_deliveries_detail_retrieve`.
- Anonymous `POST /api/v1/user/register/` always returns `202` with a message (`RegistrationAccepted`), whether or not the address already has an account. Staff still receive `201` with the user.
- Enabling an organization module is restricted to platform staff.

## 0.1.0

Initial Python SDK. The API client is generated by `openapi-python-client` and called by a handwritten wrapper for configuration, authentication, retries, logging, and caching.
