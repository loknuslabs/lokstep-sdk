/** A pretend site with the portal in it, and a pretend LokStep that answers it. */
import { StrictMode } from "react";
import { cleanup, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, Route, Routes, useLocation, useNavigate } from "react-router";
import { afterEach, beforeEach, expect, vi } from "vitest";

import { LokStepPortal, useLokStepAccount, type LokStepPortalProps } from "../src/index";

export const SITE = "https://app.example.com";
const API = "/api/v1/portal";
export const ME = `${API}/me/`;
export const LICENSES = `${API}/licenses/`;
export const DOWNLOADS = `${API}/downloads/`;
export const PAYMENTS = `${API}/payments/`;
export const BETA = `${API}/beta/`;
export const JOIN = `${API}/beta/join/`;
export const PRODUCTS = `${API}/products/`;
export const CHECKOUT = `${API}/checkout/`;
export const ACCEPT = `${API}/terms/accept/`;
export const SIGN_OUT = `${API}/sign-out/`;
export const TOKEN = "/api/v1/portal-sign-in/token/";

export const TERMS = {
  current: {
    version: "1.0",
    terms_url: "https://example.com/terms",
    privacy_url: "https://example.com/privacy",
    published_at: "2026-12-01T00:00:00",
  },
  accepted: true,
  accepted_before: true,
  held_licenses: 0,
};
export const CUSTOMER = {
  email: "ana@example.com",
  first_name: "Ana",
  last_name: "Lima",
  email_verified: true,
  app: { id: "app-1", name: "Acme Notes" },
  terms: TERMS,
};
export const NO_BETA = { status: "none", name: "", joined: false, can_join: false, needs_payment: false };
export const NOT_FOR_SALE = { products: [], can_buy: false, reason: "not_for_sale" };

export const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });
export const list = (...results: unknown[]) => json({ count: results.length, next: null, previous: null, results });
export const tokens = () => json({ access_token: "access-1", refresh_token: "refresh-1" });

interface Call {
  method: string;
  path: string;
  query: string;
  body: string;
}

/** Fresh for every test. `answers` says what LokStep answers per address. Without one it can't be reached. */
export const site = {
  page: { origin: SITE, href: `${SITE}/`, assign: vi.fn<(url: string) => void>() },
  calls: [] as Call[],
  answers: {} as Record<string, (call: Call) => Response | Promise<Response>>,
  clientId: "",
};
let count = 0;

beforeEach(() => {
  // A client of its own, because the portal keeps one account per client for as long as the page is open.
  site.clientId = `client-${++count}`;
  site.calls = [];
  site.answers = {
    [ME]: () => json(CUSTOMER),
    [LICENSES]: () => list(),
    [DOWNLOADS]: () => list(),
    [PAYMENTS]: () => list(),
    [BETA]: () => json(NO_BETA),
    [PRODUCTS]: () => json(NOT_FOR_SALE),
  };
  site.page = { origin: SITE, href: `${SITE}/`, assign: vi.fn<(url: string) => void>() };
  vi.stubGlobal("location", site.page);
  vi.stubGlobal("history", {
    state: null,
    replaceState: (_state: unknown, _title: string, path: string) =>
      (site.page.href = new URL(path, site.page.href).href),
  });
  vi.stubGlobal("fetch", async (input: Request) => {
    const { pathname, search } = new URL(input.url);
    const call = { method: input.method, path: pathname, query: search, body: await input.clone().text() };
    site.calls.push(call);
    const answer = site.answers[pathname];
    if (!answer) throw new TypeError("offline");
    return answer(call);
  });
});

afterEach(() => {
  cleanup();
  sessionStorage.clear();
  vi.useRealTimers();
  vi.unstubAllGlobals();
});

export const settings = () => ({ applicationId: "app-1", clientId: site.clientId, basePath: "/account" });
export const paths = () => site.calls.map((call) => call.path);
export const callsTo = (path: string) => site.calls.filter((call) => call.path === path);

export function Header() {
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

type Options = Pick<LokStepPortalProps, "extraPages" | "hide"> & { strict?: boolean };

export function open(address: string, { strict, ...props }: Options = {}) {
  site.page.href = SITE + address;
  const page = (
    <MemoryRouter initialEntries={["/", address]}>
      <Header />
      <Routes>
        <Route path="/account/*" element={<LokStepPortal {...settings()} {...props} />} />
      </Routes>
      <Address />
    </MemoryRouter>
  );
  return render(strict ? <StrictMode>{page}</StrictMode> : page);
}

export function signedIn(client = site.clientId) {
  sessionStorage.setItem(
    `lokstep.portal.${client}.tokens`,
    JSON.stringify({ accessToken: "access-1", refreshToken: "refresh-1" }),
  );
}

export const press = async (name: string | RegExp) => userEvent.click(await screen.findByRole("button", { name }));

/** Presses "Sign in" and returns the address of the shared sign-in page. */
export async function pressSignIn(name = "Sign in") {
  await press(name);
  await waitFor(() => expect(site.page.assign).toHaveBeenCalled());
  return new URL(site.page.assign.mock.lastCall![0]);
}

/** Starts at `from`, signs in, and opens the callback page as the browser would. */
export async function comeBack(from: string, { strict }: { strict?: boolean } = {}) {
  const started = open(from);
  const state = (await pressSignIn()).searchParams.get("state");
  started.unmount();
  return open(`/account/callback?code=code-1&state=${state}`, { strict });
}
