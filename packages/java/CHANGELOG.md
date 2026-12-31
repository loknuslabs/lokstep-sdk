# Changelog

## 1.8.0

- Regenerated from LokSTEP API 1.15.0, which publishes and assigns several beta tasks in one call:
  - `v1BetaTasksPublishSeveralCreate` publishes the listed tasks of an app, or all its drafts.
  - `v1BetaTasksAssignSeveralCreate` gives the listed or all published tasks to the listed or all testers, and says what was skipped and why.
  - A beta task can have `for_all_testers`: everyone who tests has it, also people who join later. It is missing while it is off.
- Existing calls stay the same.

## 1.7.0

- Regenerated from LokSTEP API 1.14.0, which adds two calls for install and update scripts. Neither needs a sign-in:
  - `v1RuntimeLicenseVersionsCreate` checks a license key and lists the server and client versions it opens. It uses none of the key's machines.
  - `v1RuntimeLicenseReleaseCreate` gives an installation's machine back.
- Existing calls stay the same.

## 1.6.0

- New `categories(page)` and `listByCategory(category, page)` on `publicApi().blog()` and `publicApi().faq()`, so your site can group posts and questions. Needs LokSTEP API 1.13.0.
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
- **`v1PublicDiscoverBlogPostsList` and `v1PublicDiscoverFaqsList` now take a category's id** after the app, **`v1UserEntitlementsRetrieve` takes `details`** after it, and **`v1BuildsList` takes a `status`** at the end. Pass null for what you had before.

## 1.5.0

- Regenerated from LokSTEP API 1.12.0. A license now needs two texts: LokSTEP's own terms and the app's. `current` is the next one to accept, and its new `app_name` says whose it is (empty for LokSTEP's).
- **`v1PublicTermsRetrieve` and `v1TermsRetrieve` now take the app's id.** Pass null for LokSTEP's own text, or for the apps you have a license for that waits.
- For apps with a captcha, the newsletter sign-up takes `captchaToken`: the answer of Cloudflare Turnstile. Without a good one LokSTEP answers 403.

## 1.4.0

- An answer with fields that this version doesn't know is accepted. Until now the whole call failed, so **update before your LokSTEP moves to API 1.10.2**: 1.3.0 and older can fail on payments, newsletter subscribers, the session list and the signed-in user's details. Unknown fields are in `getAdditionalProperties()`.
- Regenerated from LokSTEP API 1.10.2, which adds organization invitations, your own invitations and changing your email address.
- Granting a role by email now always sends an invitation. The person gets the role when they accept.
- For the release notes of beta and dev builds, set `licenseKey` on `RuntimeReleaseNotesRequestRequest`. From API 1.10.2 they are empty without it.
- `getToken()` of a beta invitation is always null. It is only in the invitation email.

## 1.3.0

- Regenerated from LokSTEP API 1.10.0, which adds the customer portal's lists, checkout, beta and terms.
- Needs LokSTEP API 1.10.0 or newer, because licenses and the registration status have new required fields.

## 1.2.0

- The default API address is now `https://api.lokstep.net`, where LokSTEP runs. If you set `baseUrl` to `https://api.lokstep.com`, change it.
- Regenerated from LokSTEP API 1.7.1. Reviews now include `publish_allowed`.

## 1.1.2

- No changes. Version bumped after the 1.1.1 release, as the version check requires.

## 1.1.1

- No changes. Version bumped after the 1.1.0 release, as the version check requires.

## 1.1.0

- Fixed: creating anything through a list-and-create endpoint, such as a feature request or a beta problem report, threw an error after the server had saved it. These methods now return the created object instead of a page of results.
- Fixed: every response with a date threw a `DateTimeParseException`, because the API sends UTC dates without an offset.
- Regenerated from LokSTEP API 1.4.0.
- Feature requests, feedback items and support tickets take an `app`. Send it: without it, the submission does not appear in any application's lists.
- Response types now match what the API returns. `user` and `assigned_to` are objects, not numbers, and `tags` are objects with an id and a name. Related records such as `app` and `build` can be an id or an object, so they are `Object`.

## 1.0.0

- First 1.0.0 release. The TypeScript, Python and Java SDKs and `lokstep-runtime` now share this version. No changes to the Java SDK since 0.5.0; 0.5.1 was never published.

## 0.5.1

- No changes. Version bumped after the 0.5.0 release, as the version check requires.

## 0.5.0

- Regenerated from LokSTEP API 1.2.0. Breaking: `FinalizeBuildRequestRequest` now has `checksumManifestSha256` and `fileCount` instead of `files`, `include` and `exclude`, and `FinalizeBuildResponse` no longer has `checksumManifest`.

## 0.4.1

- No changes. Version bumped after the 0.4.0 release, as the version check requires.

## 0.4.0

- **Breaking:** `licensing().validate(...)` removed (the `PATCH /api/v1/license/validate/` endpoint no longer exists); runtime validation lives in `lokstep-runtime`. The `/api/v1/license/validate/` anonymous-path marker was removed from the interceptor.
- **Not regenerated:** the Java generated client (`packages/java/lokstep-api`) is stale and has NOT been regenerated for the enforcement API; run `generate-java` (Docker/Maven) before release. These hand-written edits are uncompiled.

## 0.3.0

- New `audit()` module: `forApp`, `events`, `forOrganization`, and `platform` for scoped audit logs.
- New `appMembers()` module: grant, list, update and remove application roles, plus `entitlements()` for per-app role and capabilities.
- Regenerated for `ScopedLogEntry` audit endpoints and `AppMember` application roles.

## 0.2.0

- Renamed the Maven coordinates and Java packages. The group is `io.loknuslabs` (was `io.loknus`), the SDK artifact is `lokstep-sdk-java` (was `lokstep`), the generated client is `lokstep-sdk-java-api` (was `lokstep-api`), and the parent is `lokstep-sdk-java-parent`. Imports change from `io.loknus.lokstep` to `io.loknuslabs.lokstep`.
- `publicApi().downloads()` and `publicApi().changelog()` are implemented (`GET /api/v1/public/builds/`) instead of raising `unsupported`.
- New `licensing().issue`, `issueBulk`, `startTrial`, `claim`, `getRules`, and `updateRules`, and `builds().updateReleaseNotes`.
- Regenerated for license types, unclaimed license keys, free-trial rules, beta program license issuing, and `PublicApp.free_trial_days`.
- `LicensingModule` and `BuildsModule` now take the SDK configuration so the application id can default.
- New `registration()` module: `status` and `register` for per-application registration (`private`, `beta`, `public`). Registration is sent without credentials. A private application throws the new `RegistrationClosedException`.
- Regenerated for `App.registrationMode`, `PublicApp.registrationMode`, `GET /api/v1/public/apps/{app_id}/registration/`, and the `app` and `invitation_token` fields of `POST /api/v1/user/register/` (model `RegisterUserRequest`, was `UserRequest`).

Regenerated from the hardened API schema. Breaking changes in the generated clients:

- The duplicate simplejwt endpoints `/api/token` and `/api/token/refresh` are gone. Use `/api/auth/token` and `/api/auth/token/refresh` (`auth_token_*`).
- Newsletter subscription is double opt-in. `subscribe` returns `202` with a message, `confirm` (`POST .../confirm/`) takes the emailed `token`, and `unsubscribe` takes the signed `token` from the newsletter email instead of an email address.
- `PATCH /api/v1/license/validate/` answers every invalid license with `403` and one body (previously an unknown key returned `404`).
- Support attachments: `filename` and `content_type` are read-only and `file` links to the new authenticated `GET /api/v1/support-attachments/{id}/download/`.
- `v1_apps_notifications_deliveries_retrieve_2` is now `v1_apps_notifications_deliveries_detail_retrieve`.
- Anonymous `POST /api/v1/user/register/` always returns `202` with a message (`RegistrationAccepted`), whether or not the address already has an account. Staff still receive `201` with the user.
- Enabling an organization module is restricted to platform staff.

## 0.1.0

Initial Java SDK. `lokstep-sdk-java-api` is generated by OpenAPI Generator (`java` / `okhttp-gson`). `lokstep-sdk-java` is the handwritten client for configuration, authentication, retries, logging, and caching. Java 17 is the minimum supported release.
