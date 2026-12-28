import { StrictMode } from "react";
import { act, cleanup, render, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { renderToString } from "react-dom/server";
import { Link, MemoryRouter, Route, Routes, useLocation, useNavigate } from "react-router";
import { afterEach, beforeEach, expect, it, vi } from "vitest";

import { LokStepPortal, useLokStepAccount, type ExtraPage } from "../src/index";

const SITE = "https://app.example.com";
const CUSTOMER = {
  email: "ana@example.com",
  first_name: "Ana",
  last_name: "Lima",
  email_verified: true,
  app: { id: "app-1", name: "Acme Notes" },
};

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });
const tokens = () => json({ access_token: "access-1", refresh_token: "refresh-1" });

let page: { origin: string; href: string; assign: ReturnType<typeof vi.fn<(url: string) => void>> };
let calls: { path: string; form: URLSearchParams }[];
let answers: Record<string, () => Response | Promise<Response>>;
let clientId: string;
let count = 0;

beforeEach(() => {
  // A client of its own, because the portal keeps one account per client for as long as the page is open.
  clientId = `client-${++count}`;
  calls = [];
  answers = { "/api/v1/portal/me/": () => json(CUSTOMER) };
  page = { origin: SITE, href: `${SITE}/`, assign: vi.fn<(url: string) => void>() };
  vi.stubGlobal("location", page);
  vi.stubGlobal("history", {
    state: null,
    replaceState: (_state: unknown, _title: string, path: string) => (page.href = new URL(path, page.href).href),
  });
  vi.stubGlobal("fetch", async (input: Request) => {
    const path = new URL(input.url).pathname;
    calls.push({ path, form: new URLSearchParams(await input.clone().text()) });
    const answer = answers[path];
    if (!answer) throw new TypeError("offline");
    return answer();
  });
});

afterEach(() => {
  cleanup();
  sessionStorage.clear();
  vi.unstubAllGlobals();
});

const settings = () => ({ applicationId: "app-1", clientId, basePath: "/account" });
const paths = () => calls.map((call) => call.path);

const servers: ExtraPage = { path: "servers", label: "My servers", element: <p>Two servers</p> };

function Header() {
  const { isSignedIn } = useLokStepAccount(settings());
  return <header>{isSignedIn ? "header: Account" : "header: Sign in"}</header>;
}

function Address() {
  const { pathname, search, hash } = useLocation();
  const navigate = useNavigate();
  return (
    <footer>
      {`address: ${pathname}${search}${hash}`}
      <button onClick={() => navigate(-1)}>Back</button>
    </footer>
  );
}

function open(address: string, { extraPages, strict }: { extraPages?: ExtraPage[]; strict?: boolean } = {}) {
  page.href = SITE + address;
  const site = (
    <MemoryRouter initialEntries={["/", address]}>
      <Header />
      <Routes>
        <Route path="/account/*" element={<LokStepPortal {...settings()} extraPages={extraPages} />} />
      </Routes>
      <Address />
    </MemoryRouter>
  );
  return render(strict ? <StrictMode>{site}</StrictMode> : site);
}

function signedIn(client = clientId) {
  sessionStorage.setItem(
    `lokstep.portal.${client}.tokens`,
    JSON.stringify({ accessToken: "access-1", refreshToken: "refresh-1" }),
  );
}

/** Presses "Sign in" and returns the address of the shared sign-in page. */
async function pressSignIn(name = "Sign in") {
  await userEvent.click(await screen.findByRole("button", { name }));
  await waitFor(() => expect(page.assign).toHaveBeenCalled());
  return new URL(page.assign.mock.lastCall![0]);
}

/** Starts at `from`, signs in, and opens the callback page as the browser would. */
async function comeBack(from: string, { strict }: { strict?: boolean } = {}) {
  const started = open(from);
  const state = (await pressSignIn()).searchParams.get("state");
  started.unmount();
  return open(`/account/callback?code=code-1&state=${state}`, { strict });
}

it("asks a visitor to sign in, on the shared page, and to come back to the callback page", async () => {
  open("/account");
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  const url = await pressSignIn();
  expect(url.origin + url.pathname).toBe("https://lokstep.net/connect");
  expect(url.searchParams.get("client_id")).toBe(clientId);
  expect(url.searchParams.get("redirect_uri")).toBe(`${SITE}/account/callback`);
  expect(calls).toHaveLength(0);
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
  answers["/api/v1/portal-sign-in/token/"] = tokens;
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
  answers["/api/v1/portal-sign-in/token/"] = () => json({ error: "invalid_grant" }, 400);
  await comeBack("/account");
  expect((await screen.findByRole("alert")).textContent).toMatch(/sign-in didn't finish/i);
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  await pressSignIn("Sign in again");
});

it("ignores a callback that nobody asked for when the person is signed in", async () => {
  signedIn();
  open("/account/callback?code=forged&state=forged");
  expect(await screen.findByText("address: /account")).toBeTruthy();
  expect(await screen.findByText("ana@example.com")).toBeTruthy();
});

it("shows the customer's account in the app's name, and never names LokStep", async () => {
  signedIn();
  const { container } = open("/account");
  expect(await screen.findByText("Acme Notes")).toBeTruthy();
  expect(screen.getByText("Ana Lima")).toBeTruthy();
  expect(screen.getByText("ana@example.com")).toBeTruthy();
  expect(screen.queryByText(/isn.t confirmed/i)).toBeNull();
  expect(container.textContent).not.toMatch(/lokstep/i);
});

it("says when the email address isn't confirmed", async () => {
  signedIn();
  answers["/api/v1/portal/me/"] = () => json({ ...CUSTOMER, email_verified: false });
  open("/account");
  expect(await screen.findByText(/isn.t confirmed/i)).toBeTruthy();
});

it("works for a customer without a name", async () => {
  signedIn();
  answers["/api/v1/portal/me/"] = () => json({ ...CUSTOMER, first_name: "", last_name: "" });
  open("/account");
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
  open("/account", { extraPages: [servers] });
  const menu = await screen.findByRole("navigation", { name: "Account" });
  expect(within(menu).getByRole("link", { name: "Account" }).getAttribute("aria-current")).toBe("page");
  await userEvent.click(within(menu).getByRole("link", { name: "My servers" }));
  expect(screen.getByText("Two servers")).toBeTruthy();
  expect(within(menu).getByRole("link", { name: "My servers" }).getAttribute("aria-current")).toBe("page");
  expect(within(menu).getByRole("link", { name: "Account" }).getAttribute("aria-current")).toBeNull();
  expect(paths()).toEqual(["/api/v1/portal/me/"]);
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
  delete answers["/api/v1/portal/me/"];
  open("/account");
  expect(screen.getByRole("status").textContent).toMatch(/loading/i);
  expect((await screen.findByRole("alert", {}, { timeout: 5000 })).textContent).toMatch(/couldn't load it/i);
  expect(screen.getByRole("heading", { level: 1, name: "Your account" })).toBeTruthy();
  answers["/api/v1/portal/me/"] = () => json(CUSTOMER);
  await userEvent.click(screen.getByRole("button", { name: "Try again" }));
  expect(await screen.findByText("ana@example.com")).toBeTruthy();
  expect(screen.queryByRole("alert")).toBeNull();
  // The button that had the focus is gone, so the page that replaced it takes over.
  expect(document.activeElement?.textContent).toContain("Your account");
  expect(document.activeElement).not.toBe(document.body);
});

it("can sign out when the account doesn't load", async () => {
  signedIn();
  answers["/api/v1/portal/me/"] = () => json({}, 400);
  open("/account");
  await userEvent.click(await screen.findByRole("button", { name: "Sign out" }));
  expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  expect(sessionStorage).toHaveLength(0);
});

it("keeps two portals on one site apart", async () => {
  const other = `${clientId}-b`;
  signedIn();
  signedIn(other);
  answers["/api/v1/portal/me/"] = () => json({}, 400);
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
  answers["/api/v1/portal/me/"] = () => json({ ...CUSTOMER, app: { id: "app-2", name: "Other Notes" } });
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

it("marks Account as the open page when the address ends in a slash", async () => {
  signedIn();
  open("/account/", { extraPages: [servers] });
  const menu = await screen.findByRole("navigation", { name: "Account" });
  expect(within(menu).getByRole("link", { name: "Account" }).getAttribute("aria-current")).toBe("page");
});

it("shares one sign-in when the header writes the base path with a slash", async () => {
  signedIn();
  answers["/api/v1/portal/sign-out/"] = () => new Response(null, { status: 204 });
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
  open("/account");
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
  answers["/api/v1/portal/me/"] = () => json({}, 401);
  answers["/api/v1/portal-sign-in/token/"] = () => json({ error: "invalid_grant" }, 400);
  open("/account");
  expect(await screen.findByText(/your sign-in has ended/i)).toBeTruthy();
  expect(screen.getByText("header: Sign in")).toBeTruthy();
  await pressSignIn();
});

it.each([204, 500])("signs out here and in the site's header, whatever the server answers (%i)", async (status) => {
  signedIn();
  answers["/api/v1/portal/sign-out/"] = () => new Response(null, { status });
  open("/account");
  await userEvent.click(await screen.findByRole("button", { name: "Ana" }));
  await userEvent.click(await screen.findByRole("menuitem", { name: "Sign out" }));
  expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  expect(screen.getByText("header: Sign in")).toBeTruthy();
  expect(screen.queryByText(/has ended/i)).toBeNull();
  await waitFor(() => expect(document.activeElement?.textContent).toContain("Sign in to see your account."));
  expect(document.activeElement).not.toBe(document.body);
  expect(paths()).toContain("/api/v1/portal/sign-out/");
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
