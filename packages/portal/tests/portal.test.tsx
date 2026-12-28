import { act, cleanup, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { renderToString } from "react-dom/server";
import { Link, MemoryRouter, Route, Routes } from "react-router";
import { expect, it, vi } from "vitest";

import { LokStepPortal, useLokStepAccount, type ExtraPage } from "../src/index";
import {
  comeBack,
  CUSTOMER,
  Header,
  json,
  ME,
  open,
  paths,
  pressSignIn,
  settings,
  SIGN_OUT,
  signedIn,
  SITE,
  site,
  TOKEN,
  tokens,
} from "./site";

const servers: ExtraPage = { path: "servers", label: "My servers", element: <p>Two servers</p> };

it("asks a visitor to sign in, on the shared page, and to come back to the callback page", async () => {
  open("/account");
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  const url = await pressSignIn();
  expect(url.origin + url.pathname).toBe("https://lokstep.net/connect");
  expect(url.searchParams.get("client_id")).toBe(site.clientId);
  expect(url.searchParams.get("redirect_uri")).toBe(`${SITE}/account/callback`);
  expect(site.calls).toHaveLength(0);
});

it("says so when the sign-in can't start", async () => {
  vi.stubGlobal("sessionStorage", {
    getItem: () => null,
    setItem: () => {
      throw new Error("The operation is insecure.");
    },
    clear: () => undefined,
  });
  open("/account");
  await userEvent.click(screen.getByRole("button", { name: "Sign in" }));
  expect((await screen.findByRole("alert")).textContent).toMatch(/couldn't open the sign-in page/i);
});

it.each([false, true])("finishes the sign-in and returns to the page it started from (strict mode: %s)", async (strict) => {
  site.answers[TOKEN] = tokens;
  await comeBack("/account/servers?sort=name#new", { strict });
  expect(await screen.findByText("address: /account/servers?sort=name#new")).toBeTruthy();
  expect(await screen.findByText("header: Account")).toBeTruthy();
  expect(screen.queryByRole("alert")).toBeNull();
  expect(paths().filter((path) => path.includes("token"))).toHaveLength(1);
  // Back must not open the used callback again.
  await userEvent.click(screen.getByRole("button", { name: "Back" }));
  expect(screen.getByText("address: /")).toBeTruthy();
});

it("lets the person try again when the sign-in is refused", async () => {
  site.answers[TOKEN] = () => json({ error: "invalid_grant" }, 400);
  await comeBack("/account");
  expect((await screen.findByRole("alert")).textContent).toMatch(/sign-in didn't finish/i);
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  await pressSignIn("Sign in again");
});

it("ignores a callback that nobody asked for when the person is signed in", async () => {
  signedIn();
  open("/account/callback?code=forged&state=forged");
  expect(await screen.findByText("address: /account/licenses")).toBeTruthy();
  expect(await screen.findByRole("heading", { level: 1, name: "Licenses" })).toBeTruthy();
});

it("shows the customer's account in the app's name, and never names LokStep", async () => {
  signedIn();
  const { container } = open("/account/profile");
  expect(await screen.findByText("Acme Notes")).toBeTruthy();
  expect(screen.getByText("Ana Lima")).toBeTruthy();
  expect(screen.getByText("ana@example.com")).toBeTruthy();
  expect(screen.queryByText(/isn.t confirmed/i)).toBeNull();
  expect(container.textContent).not.toMatch(/lokstep/i);
});

it("says when the email address isn't confirmed", async () => {
  signedIn();
  site.answers[ME] = () => json({ ...CUSTOMER, email_verified: false });
  open("/account/profile");
  expect(await screen.findByText(/isn.t confirmed/i)).toBeTruthy();
});

it("works for a customer without a name", async () => {
  signedIn();
  site.answers[ME] = () => json({ ...CUSTOMER, first_name: "", last_name: "" });
  open("/account/profile");
  expect(await screen.findByRole("button", { name: "ana@example.com" })).toBeTruthy();
  expect(screen.queryByText("Name")).toBeNull();
});

it("links to the security settings in a new tab", async () => {
  signedIn();
  open("/account");
  const link = await screen.findByRole("link", { name: "Security (opens in a new tab)" });
  expect(link.getAttribute("href")).toBe("https://lokstep.net/app/security");
  expect(link.getAttribute("target")).toBe("_blank");
});

it("adds the site's own pages to the same menu", async () => {
  signedIn();
  open("/account/profile", { extraPages: [servers] });
  const menu = await screen.findByRole("navigation", { name: "Account" });
  expect(within(menu).getAllByRole("link").map((link) => link.textContent)).toEqual([
    "Licenses",
    "Downloads",
    "Payments",
    "Account",
    "My servers",
    "Security ↗",
  ]);
  expect(within(menu).getByRole("link", { name: "Account" }).getAttribute("aria-current")).toBe("page");
  await userEvent.click(within(menu).getByRole("link", { name: "My servers" }));
  expect(screen.getByText("Two servers")).toBeTruthy();
  expect(within(menu).getByRole("link", { name: "My servers" }).getAttribute("aria-current")).toBe("page");
  expect(within(menu).getByRole("link", { name: "Account" }).getAttribute("aria-current")).toBeNull();
  expect(paths()).toEqual([ME]);
});

it("keeps the site's own pages behind the sign-in", () => {
  open("/account/servers", { extraPages: [servers] });
  expect(screen.queryByText("Two servers")).toBeNull();
  expect(screen.getByRole("button", { name: "Sign in" })).toBeTruthy();
});

it("says when a page doesn't exist", async () => {
  signedIn();
  open("/account/nothing");
  expect(await screen.findByRole("heading", { name: "Page not found" })).toBeTruthy();
});

it("shows that it is loading, then a retry when the server can't be reached", async () => {
  signedIn();
  delete site.answers[ME];
  open("/account/profile");
  expect(screen.getByRole("status").textContent).toMatch(/loading/i);
  expect((await screen.findByRole("alert", {}, { timeout: 5000 })).textContent).toMatch(/couldn't load it/i);
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  site.answers[ME] = () => json(CUSTOMER);
  await userEvent.click(screen.getByRole("button", { name: "Try again" }));
  expect(await screen.findByText("ana@example.com")).toBeTruthy();
  expect(screen.queryByRole("alert")).toBeNull();
  // The button that had the focus is gone, so the page that replaced it takes over.
  expect(document.activeElement?.textContent).toContain("Your account");
  expect(document.activeElement).not.toBe(document.body);
});

it("can sign out when the account doesn't load", async () => {
  signedIn();
  site.answers[ME] = () => json({}, 400);
  open("/account");
  await userEvent.click(await screen.findByRole("button", { name: "Sign out" }));
  expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  expect(sessionStorage).toHaveLength(0);
});

it("keeps two portals on one site apart", async () => {
  const other = `${site.clientId}-b`;
  signedIn();
  signedIn(other);
  site.answers[ME] = () => json({}, 400);
  render(
    <MemoryRouter initialEntries={["/a"]}>
      <Link to="/b">Other app</Link>
      <Routes>
        <Route path="/a/*" element={<LokStepPortal {...settings()} basePath="/a" />} />
        <Route path="/b/*" element={<LokStepPortal {...settings()} basePath="/b" clientId={other} />} />
      </Routes>
    </MemoryRouter>,
  );
  await screen.findByRole("alert");
  site.answers[ME] = () => json({ ...CUSTOMER, app: { id: "app-2", name: "Other Notes" } });
  await userEvent.click(screen.getByRole("link", { name: "Other app" }));
  expect(screen.queryByRole("alert")).toBeNull();
  expect(await screen.findByText("Other Notes")).toBeTruthy();
});

it("lets the site's own page have pages under it", async () => {
  signedIn();
  open("/account/servers/42", { extraPages: [{ ...servers, path: "servers/*" }] });
  const link = await screen.findByRole("link", { name: "My servers" });
  expect(screen.getByText("Two servers")).toBeTruthy();
  expect(link.getAttribute("href")).toBe("/account/servers");
  expect(link.getAttribute("aria-current")).toBe("page");
});

it.each(["/account", "/account/", "/account/licenses/"])("opens the licenses at %s", async (address) => {
  signedIn();
  open(address);
  expect(await screen.findByRole("heading", { level: 1, name: "Licenses" })).toBeTruthy();
  expect(screen.getByRole("link", { name: "Licenses" }).getAttribute("aria-current")).toBe("page");
  // Back leaves the portal, not to the address that only sends people on.
  await userEvent.click(screen.getByRole("button", { name: "Back" }));
  expect(screen.getByText("address: /")).toBeTruthy();
});

it("leaves out what the site hides, and opens the first page that is left", async () => {
  signedIn();
  open("/account", { hide: ["licenses", "payments"] });
  expect(await screen.findByRole("heading", { level: 1, name: "Downloads" })).toBeTruthy();
  expect(screen.queryByRole("link", { name: "Licenses" })).toBeNull();
  expect(screen.queryByRole("link", { name: "Payments" })).toBeNull();
  cleanup();
  open("/account/payments", { hide: ["licenses", "downloads", "payments"] });
  expect(await screen.findByRole("heading", { name: "Page not found" })).toBeTruthy();
  await userEvent.click(screen.getByRole("link", { name: "Go to your account" }));
  expect(await screen.findByText("address: /account/profile")).toBeTruthy();
});

it("shares one sign-in when the header writes the base path with a slash", async () => {
  signedIn();
  site.answers[SIGN_OUT] = () => new Response(null, { status: 204 });
  function SlashHeader() {
    return <header>{String(useLokStepAccount({ ...settings(), basePath: "/account/" }).isSignedIn)}</header>;
  }
  render(<SlashHeader />);
  open("/account");
  expect(screen.getByText("true")).toBeTruthy();
  await userEvent.click(await screen.findByRole("button", { name: "Ana" }));
  await userEvent.click(await screen.findByRole("menuitem", { name: "Sign out" }));
  expect(await screen.findByText("false")).toBeTruthy();
});

it("notices a sign-out elsewhere when the browser brings an old page back", async () => {
  signedIn();
  open("/account/profile");
  await screen.findByText("ana@example.com");
  sessionStorage.clear();
  act(() => void window.dispatchEvent(Object.assign(new Event("pageshow"), { persisted: true })));
  expect(screen.queryByText("ana@example.com")).toBeNull();
  expect(screen.getByText("header: Sign in")).toBeTruthy();
});

it("renders on a server as signed out", () => {
  vi.stubGlobal("location", undefined);
  const html = renderToString(
    <MemoryRouter initialEntries={["/account"]}>
      <Header />
      <Routes>
        <Route path="/account/*" element={<LokStepPortal {...settings()} />} />
      </Routes>
    </MemoryRouter>,
  );
  expect(html).toContain("header: Sign in");
  expect(html).toContain("Sign in to see your account.");
});

it("asks to sign in again when the sign-in has ended", async () => {
  signedIn();
  site.answers[ME] = () => json({}, 401);
  site.answers[TOKEN] = () => json({ error: "invalid_grant" }, 400);
  open("/account");
  expect(await screen.findByText(/your sign-in has ended/i)).toBeTruthy();
  expect(screen.getByText("header: Sign in")).toBeTruthy();
  await pressSignIn();
});

it.each([204, 500])("signs out here and in the site's header, whatever the server answers (%i)", async (status) => {
  signedIn();
  site.answers[SIGN_OUT] = () => new Response(null, { status });
  open("/account");
  await userEvent.click(await screen.findByRole("button", { name: "Ana" }));
  await userEvent.click(await screen.findByRole("menuitem", { name: "Sign out" }));
  expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  expect(screen.getByText("header: Sign in")).toBeTruthy();
  expect(screen.queryByText(/has ended/i)).toBeNull();
  await waitFor(() => expect(document.activeElement?.textContent).toContain("Sign in to see your account."));
  expect(document.activeElement).not.toBe(document.body);
  expect(paths()).toContain(SIGN_OUT);
  expect(sessionStorage).toHaveLength(0);
});

it("can use another API and sign-in page, for local work", async () => {
  render(
    <MemoryRouter initialEntries={["/account"]}>
      <Routes>
        <Route
          path="/account/*"
          element={
            <LokStepPortal {...settings()} apiUrl="http://localhost:8000" signInPage="http://localhost:5173/connect" />
          }
        />
      </Routes>
    </MemoryRouter>,
  );
  expect((await pressSignIn()).origin).toBe("http://localhost:5173");
});

it("refuses a base path that isn't a path", () => {
  const quiet = vi.spyOn(console, "error").mockImplementation(() => undefined);
  expect(() =>
    render(
      <MemoryRouter>
        <LokStepPortal {...settings()} basePath="account" />
      </MemoryRouter>,
    ),
  ).toThrow(/basePath/);
  quiet.mockRestore();
});
