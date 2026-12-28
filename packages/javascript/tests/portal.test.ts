import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { LokSTEP, LokSTEPError, type PortalStorage } from "../src/index";

const APP_ID = "11111111-1111-1111-1111-111111111111";
const API = "https://api.example.com";
const TOKEN_URL = `${API}/api/v1/portal-sign-in/token/`;
const ME_URL = `${API}/api/v1/portal/me/`;
const SIGN_OUT_URL = `${API}/api/v1/portal/sign-out/`;
const CALLBACK = "https://app.example.com/account/callback";
const ME = {
  email: "ana@example.com",
  first_name: "Ana",
  last_name: "Lima",
  email_verified: true,
  app: { id: APP_ID, name: "Acme Notes" },
};

function memoryStorage(): PortalStorage & { values: Map<string, string> } {
  const values = new Map<string, string>();
  return {
    values,
    getItem: (key) => values.get(key) ?? null,
    setItem: (key, value) => void values.set(key, value),
    removeItem: (key) => void values.delete(key),
  };
}

function fields(params: URLSearchParams): Record<string, string> {
  const output: Record<string, string> = {};
  params.forEach((value, name) => (output[name] = value));
  return output;
}

async function sha256(text: string): Promise<string> {
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return btoa(String.fromCharCode(...new Uint8Array(digest))).replace(/[+/=]/g, (c) => ({ "+": "-", "/": "_" })[c] ?? "");
}

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json" } });

const tokens = (n: number) =>
  json({
    access_token: `access-${n}`,
    refresh_token: `refresh-${n}`,
    token_type: "Bearer",
    expires_in: 900,
    refresh_expires_in: 432000,
    scope: "portal",
  });

const refused = () => json({ error: "invalid_grant" }, 400);
const notSignedIn = () => json({ detail: "You aren't signed in. Sign in and try again." }, 401);

interface Call {
  url: string;
  method: string;
  authorization: string | null;
  contentType: string | null;
  form: Record<string, string>;
  body: string;
}

type Answer = (call: Call) => Response | Promise<Response>;

let storage: ReturnType<typeof memoryStorage>;
let calls: Call[];
let answer: Answer;

const fetchImpl: typeof fetch = async (input, init) => {
  const request = new Request(input, init);
  const body = await request.text();
  const call = {
    url: request.url,
    method: request.method,
    authorization: request.headers.get("authorization"),
    contentType: request.headers.get("content-type"),
    form: fields(new URLSearchParams(body)),
    body,
  };
  calls.push(call);
  return answer(call);
};

function portal(options: Partial<ConstructorParameters<typeof LokSTEP>[0]> = {}) {
  return new LokSTEP({ applicationId: APP_ID, baseUrl: API, fetch: fetchImpl, retries: 0, ...options }).portal({
    clientId: "client-1",
    callbackUrl: CALLBACK,
    storage,
  });
}

/** Goes through a whole sign-in, then forgets the calls it made. */
async function signedIn(account = portal()) {
  const state = new URL(await account.signInUrl()).searchParams.get("state");
  answer = () => tokens(1);
  await account.finishSignIn(`${CALLBACK}?code=code-1&state=${state}`);
  calls = [];
  return account;
}

const tokenCalls = () => calls.filter((call) => call.url === TOKEN_URL);

beforeEach(() => {
  storage = memoryStorage();
  calls = [];
  answer = () => json({}, 500);
});

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("portal: starting a sign-in", () => {
  it("builds the address of the shared sign-in page", async () => {
    const url = new URL(await portal().signInUrl());
    expect(url.origin + url.pathname).toBe("https://lokstep.net/connect");
    const { state, code_challenge, ...rest } = fields(url.searchParams);
    expect(rest).toEqual({
      client_id: "client-1",
      redirect_uri: CALLBACK,
      scope: "portal",
      response_type: "code",
      code_challenge_method: "S256",
    });
    expect(state).toMatch(/^[\w-]{43}$/);
    expect(code_challenge).toMatch(/^[\w-]{43}$/);
    expect(calls).toHaveLength(0);
  });

  it("uses a new state and challenge every time", async () => {
    const [first, second] = [new URL(await portal().signInUrl()), new URL(await portal().signInUrl())];
    for (const name of ["state", "code_challenge"]) {
      expect(first.searchParams.get(name)).not.toBe(second.searchParams.get(name));
    }
  });

  it("can use another sign-in page", async () => {
    const account = new LokSTEP({ applicationId: APP_ID }).portal({
      clientId: "client-1",
      callbackUrl: CALLBACK,
      signInPage: "http://localhost:5173/connect",
      storage,
    });
    expect(await account.signInUrl()).toMatch(/^http:\/\/localhost:5173\/connect\?/);
  });

  it("sends the browser there", async () => {
    const assign = vi.fn();
    vi.stubGlobal("location", { assign });
    await portal().signIn();
    expect(assign).toHaveBeenCalledExactlyOnceWith(expect.stringMatching(/^https:\/\/lokstep\.net\/connect\?/));
  });

  it.each(["https://evil.example.com/", "//evil.example.com", "/\\evil.example.com", "javascript:alert(1)"])(
    "refuses to come back to %s",
    async (returnTo) => {
      await expect(portal().signInUrl({ returnTo })).rejects.toThrow(/returnTo/);
    },
  );

  it.each([
    [{ clientId: " ", callbackUrl: CALLBACK }, /clientId/],
    [{ clientId: "client-1", callbackUrl: "/account/callback" }, /callbackUrl/],
    [{ clientId: "client-1", callbackUrl: CALLBACK, signInPage: "connect" }, /signInPage/],
  ])("checks its options", (options, message) => {
    expect(() => new LokSTEP({ applicationId: APP_ID }).portal(options)).toThrow(message);
  });
});

describe("portal: finishing a sign-in", () => {
  it("exchanges the code with the verifier that matches the challenge", async () => {
    const account = portal();
    const url = new URL(await account.signInUrl({ returnTo: "/account/payments?page=2#latest" }));
    answer = () => tokens(1);
    expect(account.isSignedIn()).toBe(false);

    const result = await account.finishSignIn(`${CALLBACK}?code=code-1&state=${url.searchParams.get("state")}`);

    expect(result).toEqual({ returnTo: "/account/payments?page=2#latest" });
    expect(account.isSignedIn()).toBe(true);
    expect(calls).toHaveLength(1);
    expect(calls[0]).toMatchObject({
      url: TOKEN_URL,
      method: "POST",
      authorization: null,
      contentType: "application/x-www-form-urlencoded",
    });
    const { code_verifier, ...form } = calls[0]!.form;
    expect(form).toEqual({
      grant_type: "authorization_code",
      client_id: "client-1",
      code: "code-1",
      redirect_uri: CALLBACK,
    });
    expect(await sha256(code_verifier!)).toBe(url.searchParams.get("code_challenge"));
  });

  it("never sends the app's own credentials", async () => {
    const account = await signedIn(portal({ apiKey: "lk_prefix.secret" }));
    answer = () => json(ME);
    await account.me();
    expect(calls[0]?.authorization).toBe("Bearer access-1");
    await account.signInUrl();
    const state = JSON.parse([...storage.values.values()].find((value) => value.includes("state"))!).state;
    answer = () => tokens(2);
    await account.finishSignIn(`${CALLBACK}?code=code-2&state=${state}`);
    expect(tokenCalls()[0]?.authorization).toBeNull();
  });

  it("refuses an answer to a sign-in that this tab didn't start", async () => {
    const account = portal();
    await account.signInUrl();
    for (const address of [`${CALLBACK}?code=code-1&state=other`, `${CALLBACK}?code=code-1`]) {
      await expect(account.finishSignIn(address)).rejects.toMatchObject({ code: "sign_in_failed" });
    }
    expect(calls).toHaveLength(0);
    expect(account.isSignedIn()).toBe(false);
  });

  it("uses each sign-in once", async () => {
    const account = portal();
    const state = new URL(await account.signInUrl()).searchParams.get("state");
    answer = () => tokens(1);
    const address = `${CALLBACK}?code=code-1&state=${state}`;
    await account.finishSignIn(address);
    await expect(account.finishSignIn(address)).rejects.toMatchObject({ code: "sign_in_failed" });
    expect(calls).toHaveLength(1);
    expect(account.isSignedIn()).toBe(true);
  });

  it("reports a refused code as a failed sign-in", async () => {
    const account = portal();
    const state = new URL(await account.signInUrl()).searchParams.get("state");
    answer = refused;
    await expect(account.finishSignIn(`${CALLBACK}?code=code-1&state=${state}`)).rejects.toMatchObject({
      name: "LokSTEPError",
      code: "sign_in_failed",
      status: 400,
    });
    expect(account.isSignedIn()).toBe(false);
  });

  it("reads the page's own address and takes the code out of it before anything is sent", async () => {
    const account = portal();
    const state = new URL(await account.signInUrl()).searchParams.get("state");
    const replaceState = vi.fn();
    vi.stubGlobal("location", { href: `${CALLBACK}?code=code-1&state=${state}&lang=en#top` });
    vi.stubGlobal("history", { state: { key: "k" }, replaceState });
    answer = () => {
      expect(replaceState).toHaveBeenCalledExactlyOnceWith({ key: "k" }, "", "/account/callback?lang=en#top");
      return tokens(1);
    };
    await account.finishSignIn();
    expect(account.isSignedIn()).toBe(true);
    expect.assertions(2);
  });
});

describe("portal: finishing a sign-in twice on one page, as React does in development", () => {
  async function openCallback(status: "accepted" | "refused") {
    const state = new URL(await portal().signInUrl({ returnTo: "/account" })).searchParams.get("state");
    const page = { href: `${CALLBACK}?code=code-1&state=${state}` };
    vi.stubGlobal("location", page);
    vi.stubGlobal("history", {
      state: null,
      replaceState: (_state: unknown, _title: string, path: string) => (page.href = new URL(path, page.href).href),
    });
    answer = () => (status === "accepted" ? tokens(1) : refused());
  }

  it("gives both calls the same result, also from two portals", async () => {
    await openCallback("accepted");
    expect(await Promise.all([portal().finishSignIn(), portal().finishSignIn()])).toEqual([
      { returnTo: "/account" },
      { returnTo: "/account" },
    ]);
    expect(calls).toHaveLength(1);
  });

  it("gives both calls the same failure", async () => {
    await openCallback("refused");
    const results = await Promise.allSettled([portal().finishSignIn(), portal().finishSignIn()]);
    expect(results.map((result) => result.status)).toEqual(["rejected", "rejected"]);
    expect(calls).toHaveLength(1);
  });

  it("doesn't repeat an old success after signing out", async () => {
    await openCallback("accepted");
    const account = portal();
    await account.finishSignIn();
    answer = () => new Response(null, { status: 204 });
    await account.signOut();
    await expect(account.finishSignIn()).rejects.toMatchObject({ code: "sign_in_failed" });
  });
});

describe("portal: using the sign-in", () => {
  it("describes the signed-in customer", async () => {
    const account = await signedIn();
    answer = () => json(ME);
    expect(await account.me()).toEqual(ME);
    expect(calls).toEqual([expect.objectContaining({ url: ME_URL, authorization: "Bearer access-1" })]);
  });

  it("keeps the sign-in for the next page of the same tab", async () => {
    await signedIn();
    expect(portal().isSignedIn()).toBe(true);
  });

  it("says when nobody is signed in, without a request", async () => {
    await expect(portal().me()).rejects.toMatchObject({ name: "LokSTEPError", code: "signed_out" });
    expect(calls).toHaveLength(0);
  });

  it("doesn't cache one customer's details for the next", async () => {
    const account = await signedIn(portal({ cache: true }));
    answer = () => new Response(JSON.stringify(ME), { headers: { "cache-control": "max-age=60" } });
    await account.me();
    await account.me();
    expect(calls).toHaveLength(2);
  });

  it("renews an expired access token and tries again", async () => {
    const account = await signedIn();
    answer = (call) => {
      if (call.url === TOKEN_URL) return tokens(2);
      return call.authorization === "Bearer access-2" ? json(ME) : notSignedIn();
    };
    expect(await account.me()).toEqual(ME);
    expect(tokenCalls().map((call) => call.form)).toEqual([
      { grant_type: "refresh_token", client_id: "client-1", refresh_token: "refresh-1" },
    ]);
    // The new pair was kept.
    calls = [];
    await account.me();
    expect(calls).toHaveLength(1);
  });

  it("renews once for requests made together", async () => {
    const account = await signedIn();
    answer = (call) => {
      if (call.url === TOKEN_URL) return tokens(2);
      return call.authorization === "Bearer access-2" ? json(ME) : notSignedIn();
    };
    expect(await Promise.all([account.me(), account.me(), account.me()])).toEqual([ME, ME, ME]);
    expect(tokenCalls()).toHaveLength(1);
  });

  it("renews once for two portals on one page, such as a header and the account page", async () => {
    const [header, page] = [await signedIn(), portal()];
    answer = (call) => {
      if (call.url === TOKEN_URL) return tokenCalls().length === 1 ? tokens(2) : refused();
      return call.authorization === "Bearer access-2" ? json(ME) : notSignedIn();
    };
    expect(await Promise.all([header.me(), page.me()])).toEqual([ME, ME]);
    expect(tokenCalls()).toHaveLength(1);
  });

  it("uses the pair another tab has stored meanwhile, when tabs share a storage", async () => {
    const account = await signedIn();
    answer = (call) => {
      if (call.url === TOKEN_URL) {
        storage.setItem(
          "lokstep.portal.client-1.tokens",
          JSON.stringify({ accessToken: "access-2", refreshToken: "refresh-2" }),
        );
        return refused();
      }
      return call.authorization === "Bearer access-2" ? json(ME) : notSignedIn();
    };
    expect(await account.me()).toEqual(ME);
    expect(account.isSignedIn()).toBe(true);
  });

  it.each([
    ["the renewal is refused", (call: Call) => (call.url === TOKEN_URL ? refused() : notSignedIn())],
    ["a renewed token is refused too", (call: Call) => (call.url === TOKEN_URL ? tokens(2) : notSignedIn())],
  ])("is signed out when %s", async (_name, server) => {
    const account = await signedIn();
    answer = server;
    await expect(account.me()).rejects.toMatchObject({ code: "signed_out" });
    expect(account.isSignedIn()).toBe(false);
    expect(storage.values.size).toBe(0);
  });

  it.each([429, 503])("stays signed in when the renewal answers %i", async (status) => {
    const account = await signedIn();
    answer = (call) => (call.url === TOKEN_URL ? json({}, status) : notSignedIn());
    await expect(account.me()).rejects.toMatchObject({ status });
    expect(account.isSignedIn()).toBe(true);
  });

  it("stays signed in when a request fails for another reason", async () => {
    const account = await signedIn();
    answer = () => json({ detail: "Slow down." }, 429);
    await expect(account.me()).rejects.toBeInstanceOf(LokSTEPError);
    expect(account.isSignedIn()).toBe(true);
    expect(tokenCalls()).toHaveLength(0);
  });
});

describe("portal: signing out", () => {
  it("ends the sign-in on the server and forgets it here", async () => {
    const account = await signedIn();
    answer = () => new Response(null, { status: 204 });
    await account.signOut();
    expect(calls).toEqual([
      expect.objectContaining({ url: SIGN_OUT_URL, method: "POST", authorization: "Bearer access-1" }),
    ]);
    expect(account.isSignedIn()).toBe(false);
    expect(storage.values.size).toBe(0);
  });

  it("renews an expired token first, so the server really ends the sign-in", async () => {
    const account = await signedIn();
    answer = (call) => {
      if (call.url === TOKEN_URL) return tokens(2);
      return call.authorization === "Bearer access-2" ? new Response(null, { status: 204 }) : notSignedIn();
    };
    await account.signOut();
    expect(calls.at(-1)).toMatchObject({ url: SIGN_OUT_URL, authorization: "Bearer access-2" });
    expect(storage.values.size).toBe(0);
  });

  it("forgets the sign-in at once, so leaving the page can't bring it back", async () => {
    const account = await signedIn();
    answer = () => new Response(null, { status: 204 });
    const leaving = account.signOut();
    expect(account.isSignedIn()).toBe(false);
    expect(storage.values.size).toBe(0);
    await leaving;
  });

  it("leaves a newer sign-in alone", async () => {
    const account = await signedIn();
    let release = () => {};
    const held = new Promise<void>((resolve) => (release = resolve));
    answer = async (call) => {
      if (call.url === TOKEN_URL) return tokens(3);
      await held;
      return new Response(null, { status: 204 });
    };
    const leaving = account.signOut();
    const state = new URL(await account.signInUrl()).searchParams.get("state");
    await account.finishSignIn(`${CALLBACK}?code=code-3&state=${state}`);
    release();
    await leaving;
    expect(account.isSignedIn()).toBe(true);
  });

  it("ends a sign-in that is being renewed", async () => {
    const account = await signedIn();
    let release = () => {};
    const held = new Promise<void>((resolve) => (release = resolve));
    answer = async (call) => {
      if (call.url === TOKEN_URL) {
        await held;
        return tokens(2);
      }
      return call.authorization === "Bearer access-2" ? new Response(null, { status: 204 }) : notSignedIn();
    };
    const reading = account.me().catch((error: unknown) => error);
    await vi.waitFor(() => expect(tokenCalls()).toHaveLength(1));
    const leaving = account.signOut();
    await vi.waitFor(() => expect(calls.at(-1)?.url).toBe(SIGN_OUT_URL));
    release();
    await leaving;
    expect(await reading).toMatchObject({ code: "signed_out" });
    expect(tokenCalls()).toHaveLength(1);
    expect(calls.at(-1)).toMatchObject({ url: SIGN_OUT_URL, authorization: "Bearer access-2" });
    expect(storage.values.size).toBe(0);
  });

  it("forgets the sign-in even when the server can't be reached, and says so", async () => {
    const account = await signedIn();
    answer = () => {
      throw new TypeError("offline");
    };
    await expect(account.signOut()).rejects.toMatchObject({ code: "network" });
    expect(account.isSignedIn()).toBe(false);
  });

  it("does nothing when the sign-in has already ended", async () => {
    const account = await signedIn();
    answer = (call) => (call.url === TOKEN_URL ? refused() : notSignedIn());
    await account.signOut();
    await account.signOut();
    expect(account.isSignedIn()).toBe(false);
  });

  it("isn't undone by a renewal that finishes later", async () => {
    const account = await signedIn();
    let release = () => {};
    const held = new Promise<void>((resolve) => (release = resolve));
    answer = async (call) => {
      if (call.url === SIGN_OUT_URL) return new Response(null, { status: 204 });
      if (call.url !== TOKEN_URL) return notSignedIn();
      await held;
      return tokens(2);
    };
    const reading = account.me().catch((error: unknown) => error);
    await vi.waitFor(() => expect(tokenCalls()).toHaveLength(1));
    await account.signOut();
    release();
    expect(await reading).toMatchObject({ code: "signed_out" });
    expect(account.isSignedIn()).toBe(false);
  });
});

describe("portal: where the sign-in is kept", () => {
  it("uses the tab's session storage by default", async () => {
    vi.stubGlobal("sessionStorage", storage);
    const account = new LokSTEP({ applicationId: APP_ID }).portal({ clientId: "client-1", callbackUrl: CALLBACK });
    await account.signInUrl();
    expect(storage.values.size).toBe(1);
  });

  it("keeps two apps on one site apart", async () => {
    await signedIn();
    const other = new LokSTEP({ applicationId: APP_ID }).portal({
      clientId: "client-2",
      callbackUrl: CALLBACK,
      storage,
    });
    expect(other.isSignedIn()).toBe(false);
  });

  it("counts as signed out where there is no storage, and says what is missing when used", async () => {
    const account = new LokSTEP({ applicationId: APP_ID }).portal({ clientId: "client-1", callbackUrl: CALLBACK });
    expect(account.isSignedIn()).toBe(false);
    await expect(account.signInUrl()).rejects.toThrow(/storage/);
  });

  it("counts as signed out when the browser blocks storage", () => {
    const blocked = () => {
      throw new Error("The operation is insecure.");
    };
    const account = new LokSTEP({ applicationId: APP_ID }).portal({
      clientId: "client-1",
      callbackUrl: CALLBACK,
      storage: { getItem: blocked, setItem: blocked, removeItem: blocked },
    });
    expect(account.isSignedIn()).toBe(false);
  });
});

describe("portal: what the customer sees and does", () => {
  const page = { count: 1, next: null, previous: null, results: [{ is_test: false }] };

  it.each([
    ["licenses", "licenses/?page=2&page_size=5"],
    ["payments", "payments/?page=2&page_size=5"],
    ["downloads", "downloads/?page=2&page_size=5"],
  ] as const)("reads a page of %s", async (list, path) => {
    const account = await signedIn();
    answer = () => json(page);
    expect(await account[list]({ page: 2, pageSize: 5 })).toEqual(page);
    expect(calls).toEqual([
      expect.objectContaining({ url: `${API}/api/v1/portal/${path}`, method: "GET", authorization: "Bearer access-1" }),
    ]);
  });

  it("sends no query when nothing is asked for, and can ask for the newest builds only", async () => {
    const account = await signedIn();
    answer = () => json(page);
    await account.downloads();
    await account.downloads({ latest: true });
    expect(calls.map((call) => call.url)).toEqual([
      `${API}/api/v1/portal/downloads/`,
      `${API}/api/v1/portal/downloads/?latest=true`,
    ]);
  });

  it.each([
    ["beta", "GET", "beta/"],
    ["joinBeta", "POST", "beta/join/"],
    ["products", "GET", "products/"],
  ] as const)("calls the right address for %s", async (name, method, path) => {
    const account = await signedIn();
    answer = () => json({ ok: true });
    expect(await account[name]()).toEqual({ ok: true });
    expect(calls).toEqual([expect.objectContaining({ url: `${API}/api/v1/portal/${path}`, method })]);
  });

  it("starts a purchase and asks how it ended", async () => {
    const account = await signedIn();
    answer = () => json({ id: "co-1", checkout_url: "https://pay.example.com/1" }, 201);
    const started = await account.startCheckout({ returnUrl: "https://app.example.com/account/payments" });
    expect(started.checkout_url).toBe("https://pay.example.com/1");
    expect(JSON.parse(calls[0].body)).toEqual({ return_url: "https://app.example.com/account/payments" });
    answer = () => json({ id: "co-1", status: "paid" });
    expect((await account.checkout("../me")).status).toBe("paid");
    expect(calls[1].url).toBe(`${API}/api/v1/portal/checkout/..%2Fme/`);
  });

  it("sends both confirmations with the version that was shown", async () => {
    const account = await signedIn();
    answer = () => json({ accepted: true });
    await account.acceptTerms({ version: "1.0", acceptTerms: true, confirmAdultInUs: true });
    expect(calls[0].url).toBe(`${API}/api/v1/portal/terms/accept/`);
    expect(JSON.parse(calls[0].body)).toEqual({ version: "1.0", accept_terms: true, confirm_adult_in_us: true });
  });

  it("passes on why something was refused", async () => {
    const account = await signedIn();
    answer = () => json({ detail: "Verify your email address first.", code: "email_not_verified" }, 403);
    await expect(account.joinBeta()).rejects.toMatchObject({ status: 403, code: "email_not_verified" });
    expect(account.isSignedIn()).toBe(true);
  });
});
