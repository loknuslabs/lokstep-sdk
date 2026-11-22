# @loknuslabs/sdk

Official LokSTEP SDK for TypeScript, JavaScript, browsers, and Node.js 20+. React is not a dependency. The package is published to GitHub Packages, so the scope is the `loknuslabs` organization.

## Install

```bash
npm config set @loknuslabs:registry https://npm.pkg.github.com
yarn add @loknuslabs/sdk
```

## Start

```ts
import { LokSTEP } from "@loknuslabs/sdk";

const lokstep = new LokSTEP({
  baseUrl: "https://api.lokstep.com",
  applicationId: "your-application-id",
  apiKey: "your-api-key",
  timeout: 10000,
});

const testimonials = await lokstep.public.testimonials.list();
const pricing = await lokstep.public.pricing.list();
```

`pricing`, `features`, `changelog`, `announcements`, and `downloads` raise `LokSTEPError` with code `unsupported` because those operations are not in the OpenAPI contract. `products`, `testimonials`, `blog`, `faq`, and `newsletters` call the generated public endpoints.

Public requests do not send `Authorization`. `apiKey` is sent as `Authorization: Api-Key ...` and is preferred over `accessToken` (`Authorization: Bearer ...`). Authenticated modules are `licensing`, `builds`, `payments`, `beta`, `feedback`, and `analytics`. `lokstep.raw` is the `openapi-fetch` client typed by the generated schema.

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
