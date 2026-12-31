# Changelog

## 1.8.0

- Regenerated from LokSTEP API 1.15.0, which publishes and assigns several beta tasks in one call:
  - `raw.POST("/api/v1/beta-tasks/publish/")` publishes the listed tasks of an app, or all its drafts.
  - `raw.POST("/api/v1/beta-tasks/assign/")` gives the listed or all published tasks to the listed or all testers, and says what was skipped and why.
  - A beta task can have `for_all_testers`: everyone who tests has it, also people who join later. It is missing while it is off.
- Existing calls stay the same.

## 1.7.0

- Regenerated from LokSTEP API 1.14.0, which adds two calls for install and update scripts. Neither needs a sign-in:
  - `raw.POST("/api/v1/runtime/license/versions/")` checks a license key and lists the server and client versions it opens. It uses none of the key's machines.
  - `raw.POST("/api/v1/runtime/license/release/")` gives an installation's machine back.
- Existing calls stay the same.

## 1.6.0

- New `public.blog.categories()` and `public.faq.categories()`, and `list({ category })` for one of them, so your site can group posts and questions. Needs LokSTEP API 1.13.0.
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

- New `public.terms()`: the addresses of your app's own terms and privacy policy, for your site. Needs LokSTEP API 1.11.0.
- Regenerated from LokSTEP API 1.12.0. A license now needs two texts: LokSTEP's own terms and the app's. `current` is the next one to accept, and its new `app_name` says whose it is (empty for LokSTEP's).
- `acceptTerms()` answers with the next text. Go on until `accepted` is true.
- For apps with a captcha, the body of the newsletter sign-up takes `captcha_token`: the answer of Cloudflare Turnstile. Without a good one LokSTEP answers 403.

## 1.4.0

- New `versions.releaseNotes(buildId, { licenseKey })` for a "What's new" page. From API 1.10.2, the notes of beta and dev builds need the license key.
- Regenerated from LokSTEP API 1.10.2, which adds organization invitations, your own invitations and changing your email address.
- Granting a role by email now always sends an invitation. The person gets the role when they accept.

## 1.3.1

- No changes. Version bumped after the 1.3.0 release, as the version check requires.

## 1.3.0

- The customer portal can now show licenses, downloads and payments, sell a license, join the beta and accept the terms: `licenses()`, `downloads()`, `payments()`, `products()`, `startCheckout()`, `checkout()`, `beta()`, `joinBeta()` and `acceptTerms()`. `me()` now includes `terms`.
- Regenerated from LokSTEP API 1.10.0, which adds the customer portal's lists, checkout, beta and terms.
- The new portal calls need LokSTEP API 1.10.0 or newer.

## 1.2.0

- New `lokstep.portal({ clientId, callbackUrl })`: customers sign in to your site on LokSTEP's shared page. It starts and finishes the sign-in, renews it, signs out and reads the customer with `me()`.
- The default API address is now `https://api.lokstep.net`, where LokSTEP runs. If you set `baseUrl` to `https://api.lokstep.com`, change it.
- Regenerated from LokSTEP API 1.7.1. Reviews now include `publish_allowed`.

## 1.1.2

- No changes. Version bumped after the 1.1.1 release, as the version check requires.

## 1.1.1

- No change to the package. The enforced Docker build and promote workflows can record release notes (`ci-v1.1.0`).

## 1.1.0

- Create operations are typed as the created object only, no longer as a page of results too.
- Regenerated from LokSTEP API 1.4.0.
- Feature requests, feedback items and support tickets take an `app`. Send it: without it, the submission does not appear in any application's lists.
- Response types now match what the API returns. `user` and `assigned_to` are objects, not numbers, and `tags` are objects with an id and a name. Related records such as `app` and `build` can be an id or an object, so they are `unknown`.

## 1.0.2

- No changes. Version bumped after the 1.0.1 release, as the version check requires.

## 1.0.1

- Published to the public npm registry instead of GitHub Packages, so installing needs no token. If you set `@loknuslabs:registry` to `https://npm.pkg.github.com`, remove it. The code is the same as in 1.0.0.

## 1.0.0

- First 1.0.0 release. The TypeScript, Python and Java SDKs and `lokstep-runtime` now share this version. 0.5.1 was never published.
- New `versions.check(buildId, { signal, timeoutMs })`: whether a newer build is out, for browsers, Electron and React Native. It needs no credentials and gives up after 5 seconds by default.
- Requests to `/api/v1/runtime/` never send `Authorization`, even when the client has an `apiKey` or `accessToken`.
- `LokSTEPError.code` is now set for routes that answer `{"error": "SOME_CODE"}`, such as `BUILD_IDENTITY_INVALID`.
- Works where `AbortSignal.any` is missing.
- Fixed: TypeScript projects that compile to CommonJS (`module: node16`) could not import the SDK (TS1479). Each build now points to its own type declarations.
- Fixed: `new LokSTEP()` threw `import_openapi_fetch.default is not a function` when the SDK was loaded with `require()`.

## 0.5.1

- No changes. Version bumped after the 0.5.0 release, as the version check requires.

## 0.5.0

- Regenerated from LokSTEP API 1.2.0. Breaking: the CI finalize request is now `{algorithm, checksum_manifest_sha256, file_count, runtime_manifest_sha256}` (no `files`, `include` or `exclude`), and its response no longer has `checksum_manifest`.

## 0.4.1

- No changes. Version bumped after the 0.4.0 release, as the version check requires.

## 0.4.0

- Regenerated for the build enforcement API (`/api/v1/runtime/license/validate/`, `/api/v1/runtime/versions/check/`, `/api/v1/ci/builds/...`, enforcement admin APIs).
- **Breaking:** removed `licensing.validate()`. `PATCH /api/v1/license/validate/` no longer exists; runtime license validation and version checks now belong to the separate `lokstep-runtime` package. The generated runtime operations stay reachable through the raw client.
- **Breaking:** `LicensingModule.updateRules` bodies no longer accept `max_activations` (removed from `LicenseRules`).
- Removed generated models for the old license validate, `version-upgrade-check`, `checksum_policy`, and `LicenseRules.max_activations`.

## 0.3.0

- New `audit` module: `audit.forApp()`, `audit.events()`, `audit.forOrganization()`, and `audit.platform()` for scoped audit logs.
- New `appMembers` module: grant, list, update and remove application roles, plus `appMembers.entitlements()` for per-app role and capabilities.
- Regenerated for `ScopedLogEntry` audit endpoints and `AppMember` application roles.

## 0.2.0

- Renamed the package from `@loknuslabs/sdk` to `@loknuslabs/lokstep-sdk`. Update your dependency and imports.
- `public.downloads` and `public.changelog` are implemented (`GET /api/v1/public/builds/`) instead of raising `unsupported`.
- New `licensing.issue`, `issueBulk`, `startTrial`, `claim`, `getRules`, and `updateRules`, and `builds.updateReleaseNotes`.
- Regenerated for license types, unclaimed license keys, free-trial rules, beta program license issuing, and `PublicApp.free_trial_days`.
- New `registration` module: `registration.status()` and `registration.register({ email, password, invitationToken })` for per-application registration (`private`, `beta`, `public`). Registration is sent without credentials. A private application throws the new `RegistrationClosedError`.
- Regenerated for `App.registration_mode`, `PublicApp.registration_mode`, `GET /api/v1/public/apps/{app_id}/registration/`, and the `app` and `invitation_token` fields of `POST /api/v1/user/register/` (request schema `RegisterUserRequest`, was `UserRequest`).

Regenerated from the hardened API schema. Breaking changes in the generated clients:

- The duplicate simplejwt endpoints `/api/token` and `/api/token/refresh` are gone. Use `/api/auth/token` and `/api/auth/token/refresh` (`auth_token_*`).
- Newsletter subscription is double opt-in. `subscribe` returns `202` with a message, `confirm` (`POST .../confirm/`) takes the emailed `token`, and `unsubscribe` takes the signed `token` from the newsletter email instead of an email address.
- `PATCH /api/v1/license/validate/` answers every invalid license with `403` and one body (previously an unknown key returned `404`).
- Support attachments: `filename` and `content_type` are read-only and `file` links to the new authenticated `GET /api/v1/support-attachments/{id}/download/`.
- `v1_apps_notifications_deliveries_retrieve_2` is now `v1_apps_notifications_deliveries_detail_retrieve`.
- Anonymous `POST /api/v1/user/register/` always returns `202` with a message (`RegistrationAccepted`), whether or not the address already has an account. Staff still receive `201` with the user.
- Enabling an organization module is restricted to platform staff.

## 0.1.0

Initial TypeScript SDK. API types come from `openapi-typescript`. Requests go through `openapi-fetch` and a handwritten client for configuration, authentication, retries, logging, and caching.
