# LokSTEP customer portal

A React component that gives your app's site an account area: customers sign in, see their account and open the pages you add. It looks like your site, because it takes its colors, type and spacing from your MUI theme.

Customers enter their password on LokSTEP's shared sign-in page, so your site never sees it.

This version has the sign-in and the account page. Licenses, downloads and payments come in later versions.

## Install

```bash
yarn add @loknuslabs/lokstep-portal
```

Your site needs React 19, MUI 9 with Emotion, and React Router 7.9 or newer. The package uses your site's copies.

## Use

You need your application's id and the client id of its portal, both from LokSTEP. The client id isn't a secret.

```tsx
import { LokStepPortal, useLokStepAccount } from "@loknuslabs/lokstep-portal";

const portal = {
  applicationId: "your-application-id",
  clientId: "your-portal-client-id",
  basePath: "/account",
};

function Header() {
  const { isSignedIn } = useLokStepAccount(portal);
  return <Link to="/account">{isSignedIn ? "Account" : "Sign in"}</Link>;
}

<Route
  path="/account/*"
  element={
    <LokStepPortal
      {...portal}
      extraPages={[{ path: "servers", label: "My servers", element: <Servers /> }]}
    />
  }
/>;
```

- The route must end in `/*`, and `basePath` is the same address without it. Use `"/"` when the portal is the whole site. A router with a `basename` isn't supported yet.
- The address registered for your app in LokSTEP must be `basePath` plus `/callback`, for example `https://example.com/account/callback`.
- Your server must answer every address under `basePath` with your site's page, as it does for the rest of a single-page app.
- Render the portal inside your theme, your router and your `<main>`.

| Setting | |
| --- | --- |
| `applicationId`, `clientId`, `basePath` | Required. |
| `extraPages` | Your own pages, in the portal's menu and behind its sign-in. See below. |
| `apiUrl`, `signInPage` | Another LokSTEP, for local work. |

About `extraPages`:

- `path` is a fixed address such as `servers`. For a page with its own routes under it, use `servers/*`. `callback` is taken.
- The portal hides these pages from people who aren't signed in, but it can't yet prove to your server who is asking. Don't rely on it to protect private data.
- The portal checks the sign-in when it opens. If the sign-in is ended somewhere else after that, an open page stays until it is reloaded.

A page rendered on a server shows the portal as signed out until the browser takes over.

The sign-in lasts as long as the browser tab. [The SDK's README](../javascript/README.md#customer-portal) has the details.

## The example site

`example/` is a small site with a theme of its own that mounts the portal.

1. Run LokSTEP's API and web client on your computer.
2. Register a portal for your test application with the site `http://localhost:5180`.
3. Copy `example/.env.example` to `example/.env.local` and fill in the application id and the client id.
4. Run `yarn example` and open http://localhost:5180.
