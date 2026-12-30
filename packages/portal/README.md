# LokSTEP customer portal

A React component that gives your app's site an account area: customers sign in, find their licenses, downloads and payments, and open the pages you add. It looks like your site, because it takes its colors, type and spacing from your MUI theme.

Customers enter their password on LokSTEP's shared sign-in page, so your site never sees it.

What customers find there:

| Section | Address | |
| --- | --- | --- |
| Licenses | `licenses` | Their licenses with keys and machines. Also where they join an open beta and buy a license. |
| Downloads | `downloads` | The newest builds they may download. |
| Payments | `payments` | Their payments and refunds. They come back here after paying. |
| Account | `profile` | Their name and email address. |

Until a customer has accepted the current terms, the portal asks for that before anything else, including your own pages. There are two texts: LokSTEP's own, for the account, and then your app's, for its licenses.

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
| `hide` | Sections to leave out, for example `["payments"]`. Their addresses stop working too. You can hide `licenses`, `downloads` and `payments`. |
| `extraPages` | Your own pages, in the portal's menu and behind its sign-in. See below. |
| `apiUrl`, `signInPage` | Another LokSTEP, for local work. |

About `extraPages`:

- `path` is a fixed address such as `servers`. For a page with its own routes under it, use `servers/*`. `callback`, `licenses`, `downloads`, `payments` and `profile` are taken.
- The portal hides these pages from people who aren't signed in, but it can't yet prove to your server who is asking. Don't rely on it to protect private data.
- The portal checks the sign-in when it opens. If the sign-in is ended somewhere else after that, an open page stays until it is reloaded.

A page rendered on a server shows the portal as signed out until the browser takes over.

## Betas and buying

You set both up in LokSTEP, not here:

- Customers can join when the app's beta is open and has a place left.
- They can buy when the app takes real payments and they need a license. Until then the portal shows no price and no button.
- Paying happens on Stripe's page. The portal never sees a card, and shows only what LokSTEP says about the payment, not what the address says.
- Without `licenses` there is no place to join the beta or buy.

## The sign-in

It lasts as long as the browser tab. [The SDK's README](../javascript/README.md#customer-portal) has the details.

## The example site

`example/` is a small site with a theme of its own that mounts the portal.

1. Run LokSTEP's API and web client on your computer.
2. Register a portal for your test application with the site `http://localhost:5180`.
3. Copy `example/.env.example` to `example/.env.local` and fill in the application id and the client id.
4. Run `yarn example` and open http://localhost:5180.
