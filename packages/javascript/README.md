# @loknuslabs/lokstep-sdk

Official LokSTEP SDK for TypeScript, JavaScript, browsers, and Node.js 20+. React is not a dependency.

## Install

```bash
yarn add @loknuslabs/lokstep-sdk
```

## Start

```ts
import { LokSTEP } from "@loknuslabs/lokstep-sdk";

const lokstep = new LokSTEP({
  baseUrl: "https://api.lokstep.net",
  applicationId: "your-application-id",
  apiKey: "your-api-key",
  timeout: 10000,
});

const testimonials = await lokstep.public.testimonials.list();
const pricing = await lokstep.public.pricing.list();
```

`pricing`, `features`, and `announcements` raise `LokSTEPError` with code `unsupported` because those operations are not in the OpenAPI contract. `products`, `testimonials`, `blog`, `faq`, `newsletters`, `downloads`, and `changelog` call the generated public endpoints. `downloads.list()` returns the newest stable build per component and platform, `changelog.list()` the whole stable release history with release notes; both accept `component`, `platform`, `page`, and `pageSize`. `blog` and `faq` also have `categories()`, and `list({ category })` for one of them. `terms()` returns the addresses of your app's own terms and privacy policy, or null.

Licensing without a payment (org owners and admins): `licensing.issue(body)`, `licensing.issueBulk({ recipients | count, license_type })`. A signed-in user can `licensing.startTrial()` when the app offers a free trial and `licensing.claim(key)` for a key issued to their email. Owners manage trial settings with `licensing.getRules()` and `licensing.updateRules({ allow_free_trial, trial_days })`. `builds.updateReleaseNotes({ versionNumber, component, releaseNotes })` rewrites the notes of every platform build of a version.

Per-application registration: the application administrator sets registration to `private` (closed), `beta` (invitation required) or `public` (open) in LokSTEP, so your app never needs a code change to open up. Call `registration.status()` first to hide or replace your signup form, then `registration.register({ email, password, first_name, last_name, invitationToken })`. Registration is always sent without credentials and scoped to `applicationId`. A private application throws `RegistrationClosedError` (`registrationMode`, `code: "registration_closed"`). Free trials are separate: they depend only on the app's license rules. A beta application only registers callers who pass the `invitationToken` from their invitation email; every other beta caller gets the same acknowledgement as a success, so rely on `status()` to tell users the beta is invite-only. The mode only protects registration flows that declare the application, so keep checking access (license or beta membership) in your own app for hard enforcement.

Update checks for client apps: `versions.check(buildId)` asks whether a newer build is out for the same app, channel, distribution, platform and architecture.

```ts
const { updateAvailable, latest } = await lokstep.versions.check(buildId, { timeoutMs: 5000 });
// latest: { buildId, version, releaseLink, releasedAt } or null
```

It works in browsers, Electron and React Native, and needs no `apiKey`: requests to `/api/v1/runtime/` never send credentials, even when the client has them. It gives up after `timeoutMs` (5000 by default; the client's own `timeout` also applies). An unknown or revoked build throws code `BUILD_IDENTITY_INVALID`. Treat any failure as "no update" so that an update check never gets in your app's way.

For a "What's new" page, `versions.releaseNotes(buildId)` returns the notes of the installed build and of up to 10 newer ones. Pass the installation's license key in beta and dev builds, or their notes come back empty:

```ts
const { current, newer } = await lokstep.versions.releaseNotes(buildId, { licenseKey });
// each: { version, releaseNotes, releaseLink, releasedAt }
```

The notes are plain text or Markdown from the publisher: escape them before you show them.

## Customer portal

`lokstep.portal()` signs your customers in on your own site. They enter their password on LokSTEP's shared sign-in page, so your site never sees it, and the tokens your site gets back only work for your app. It runs in the browser and needs no `apiKey`.

```ts
const account = new LokSTEP({ applicationId: "your-application-id" }).portal({
  clientId: "your-portal-client-id",
  callbackUrl: "https://example.com/account/callback",
});

// The "Sign in" button:
await account.signIn({ returnTo: "/account/licenses" });

// On the callback page:
const { returnTo } = await account.finishSignIn();

// Anywhere, once signed in:
const customer = await account.me(); // email, first_name, last_name, email_verified, app, terms
const { results } = await account.licenses(); // this customer's own, for your app only
await account.signOut();
```

- `callbackUrl` must be exactly the address registered for your app in LokSTEP. The page must use `https`, or `localhost` while you develop.
- `finishSignIn()` takes the one-time code out of the address bar. After any error from it, let the person sign in again. The code is `sign_in_failed` when LokSTEP refused the sign-in.
- `me()` renews an expired sign-in for you. If it throws code `signed_out`, the sign-in has ended: show "Sign in". After any other error from it the person is still signed in.
- `licenses()`, `downloads()` and `payments()` return one page: `count` and `results`, 20 at a time. Pass `page` and `pageSize` for others, and `latest: true` to `downloads()` for the newest build of each kind.
- While `me()` says `terms.accepted` is false, show `terms.current` and send both confirmations with `acceptTerms()`. There are two texts, LokSTEP's own and then your app's (`app_name` says whose it is), so go on until `accepted` is true. Until then the customer can't join the beta or buy.
- `beta()` and `joinBeta()` cover an open beta.
- `products()` says what your app sells and whether this customer can buy it. `startCheckout({ returnUrl })` gives you the payment page's address. The customer comes back to `returnUrl` with `checkout=<id>`. Ask `checkout(id)` how it ended, and don't trust the address: it stays `open` until the payment is confirmed.
- `isSignedIn()` only looks at this tab, without a request.
- `signOut()` ends this app's sign-in, not the person's LokSTEP sign-in. It forgets the sign-in here at once, and throws if LokSTEP couldn't be told.
- The sign-in is kept in `sessionStorage`, so it ends with the tab. Pass `storage` to keep it elsewhere, but don't share one between tabs.
- A duplicated tab starts with a copy of the sign-in. Only one of the two can renew it, so the other asks the person to sign in again.
- For local work, set `baseUrl` on the client and `signInPage` on the portal.

## Credentials and options

Public requests do not send `Authorization`. `apiKey` is sent as `Authorization: Api-Key ...` and is preferred over `accessToken` (`Authorization: Bearer ...`). Authenticated modules are `licensing`, `builds`, `payments`, `beta`, `feedback`, `analytics`, `audit`, and `appMembers`. `registration` and `versions` are anonymous. `lokstep.raw` is the `openapi-fetch` client typed by the generated schema.

Application admins read `audit.forApp()`; organization owners and admins read `audit.forOrganization()`; staff read `audit.platform()`. `appMembers.grant({ email, role })` sends an invitation, and the person gets the role when they accept. It always returns the same acknowledgement, whether or not the address has an account. `appMembers.entitlements()` returns the signed-in user's effective application roles and capabilities.

`timeout` and `retryBaseDelayMs` are milliseconds. `retries: 0` disables retries. Only `GET` and `HEAD` are retried. `cache: true` stores `GET` responses that include `Cache-Control: max-age`.

Pass `fetch` to supply a custom implementation. The SDK sets `User-Agent` in Node and leaves it unset in browsers.

## Errors

`LokSTEPError` includes `status`, `code`, `requestId`, `retryable`, and `message`. Response bodies that look like stack traces are not copied into the message.

## Build

```bash
yarn install
yarn typecheck
yarn lint
yarn test
yarn build
```
