import { act, screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";

import {
  ACCEPT,
  BETA,
  callsTo,
  CHECKOUT,
  CUSTOMER,
  DOWNLOADS,
  JOIN,
  json,
  LICENSES,
  list,
  ME,
  NO_BETA,
  NOT_FOR_SALE,
  open,
  PAYMENTS,
  press,
  PRODUCTS,
  signedIn,
  SITE,
  site,
  TERMS,
} from "./site";

const KEY = "3b1f0c52-8a7e-4f0e-9d1c-2f5e6a7b9f2c";
const LICENSE = {
  key: KEY,
  license_type: "beta",
  status: "active",
  created_at: "2026-12-01T12:00:00",
  expires_at: "2027-03-31T12:00:00",
  channels: [
    { channel: "stable", used: 1, limit: 2 },
    { channel: "beta", used: 0, limit: null },
  ],
  machines: [
    { id: "3f9a1c07", channel: "stable", is_blocked: false, activated_at: "2026-12-02T12:00:00", last_seen: "2026-12-03T12:00:00" },
    { id: "77aa0b1e", channel: "beta", is_blocked: true, activated_at: "2026-12-02T12:00:00", last_seen: "2026-12-03T12:00:00" },
  ],
  is_test: false,
};
const OPEN_BETA = { status: "open", name: "Acme Beta", joined: false, can_join: true, needs_payment: false };
const SHOP = {
  products: [{ id: "price-1", name: "Acme Pro", description: "Yours for good.", unit_amount: 2500, currency: "usd" }],
  can_buy: true,
  reason: "",
};
const PAYMENT = {
  id: "pay-1",
  product_name: "Acme Pro",
  amount: "25.00",
  currency: "usd",
  payment_status: "completed",
  timestamp: "2026-12-05T12:00:00",
  refund_amount: null,
  refund_timestamp: null,
  is_test: false,
};
const BUILD = {
  id: "build-1",
  version_number: "1.4.2",
  release_notes: "Faster start.",
  release_link: "https://example.com/releases/1.4.2",
  platform: "windows",
  deployment_type: "local",
  component: "client",
  released_at: "2026-12-04T12:00:00",
  download_links: ["https://example.com/files/acme-1.4.2.exe"],
  checksum: "abc123",
  track: "stable",
  architecture: "x86_64",
};

const heading = (name: string) => screen.findByRole("heading", { name });
const refuse = (status: number, code: string, detail = "Refused.") => () => json({ detail, code }, status);

describe("licenses", () => {
  it("shows a license with its machines, and the key only when asked", async () => {
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    const { container } = open("/account/licenses");
    expect(await heading("Acme Notes beta license")).toBeTruthy();
    expect(screen.getByText("Active")).toBeTruthy();
    expect(screen.getByText("Ends Mar 31, 2027")).toBeTruthy();
    expect(screen.getByText("Stable: 1 of 2")).toBeTruthy();
    expect(screen.getByText("Beta: 0, no limit")).toBeTruthy();
    expect(screen.getByText("3f9a1c07").parentElement?.textContent).toContain("Last used Dec 3, 2026");
    expect(screen.getByText("77aa0b1e").parentElement?.textContent).toContain("Blocked");
    expect(container.innerHTML).not.toContain(KEY);
    await press("Show key");
    expect(screen.getByText(KEY)).toBeTruthy();
    await press("Hide key");
    expect(container.innerHTML).not.toContain(KEY);
    expect(container.textContent).not.toMatch(/lokstep/i);
  });

  it("copies the key", async () => {
    const user = userEvent.setup();
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    open("/account/licenses");
    await user.click(await screen.findByRole("button", { name: "Copy key" }));
    expect(await screen.findByText("Copied")).toBeTruthy();
    expect(await navigator.clipboard.readText()).toBe(KEY);
  });

  it("shows the key when the browser doesn't allow copying", async () => {
    const user = userEvent.setup();
    vi.spyOn(navigator.clipboard, "writeText").mockRejectedValue(new Error("denied"));
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    open("/account/licenses");
    await user.click(await screen.findByRole("button", { name: "Copy key" }));
    expect(await screen.findByText(KEY)).toBeTruthy();
    expect(screen.getByRole("alert").textContent).toMatch(/copy it yourself/);
  });

  it("marks a test, an ended license and one without an end", async () => {
    signedIn();
    site.answers[LICENSES] = () =>
      list(
        { ...LICENSE, key: "", status: "terms_required", expires_at: null, machines: [], channels: [] },
        { ...LICENSE, key: "a-1", license_type: "paid", status: "expired", expires_at: "2026-03-31T12:00:00", is_test: true },
      );
    open("/account/licenses");
    const [waiting, ended] = await screen.findAllByRole("article");
    expect(within(waiting).getByText("Doesn't end")).toBeTruthy();
    expect(within(waiting).queryByRole("button", { name: "Show key" })).toBeNull();
    expect(within(ended).getByText("Test")).toBeTruthy();
    expect(within(ended).getByText("Ended Mar 31, 2026")).toBeTruthy();
  });

  it("goes through long lists page by page", async () => {
    signedIn();
    site.answers[LICENSES] = ({ query }) =>
      json({ count: 21, results: [{ ...LICENSE, key: query.includes("page=2") ? "on-page-2" : "on-page-1" }] });
    open("/account/licenses");
    await userEvent.click(await screen.findByRole("button", { name: "Go to page 2" }));
    expect(await screen.findByText("Key ending in ge-2")).toBeTruthy();
    expect(screen.queryByText("Key ending in ge-1")).toBeNull();
  });

  it("offers a retry when they don't load, without the ways to get one", async () => {
    signedIn();
    site.answers[LICENSES] = () => json({}, 400);
    site.answers[PRODUCTS] = () => json(SHOP);
    open("/account/licenses");
    expect((await screen.findByRole("alert")).textContent).toMatch(/couldn't load your licenses/i);
    expect(screen.queryByRole("button", { name: /Buy/ })).toBeNull();
    site.answers[LICENSES] = () => list(LICENSE);
    await press("Try again");
    expect(await heading("Acme Notes beta license")).toBeTruthy();
    expect(document.activeElement).not.toBe(document.body);
  });

  it("still shows the licenses when the offers don't load", async () => {
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    site.answers[BETA] = () => json({}, 400);
    open("/account/licenses");
    expect(await heading("Acme Notes beta license")).toBeTruthy();
    expect((await screen.findByRole("alert")).textContent).toMatch(/ways to get a license/i);
  });

  it("says so when there is no license and no way to get one", async () => {
    signedIn();
    open("/account/licenses");
    expect(await screen.findByText("You don't have a license yet.")).toBeTruthy();
    expect(await screen.findByText(/no beta to join and nothing to buy/i)).toBeTruthy();
  });

  it("asks to sign in again when the sign-in ends in the meantime", async () => {
    signedIn();
    site.answers[LICENSES] = () => json({}, 401);
    site.answers["/api/v1/portal-sign-in/token/"] = () => json({ error: "invalid_grant" }, 400);
    open("/account/licenses");
    expect(await screen.findByText(/your sign-in has ended/i)).toBeTruthy();
  });
});

describe("the beta", () => {
  it("joins, then shows the license", async () => {
    signedIn();
    site.answers[BETA] = () => json(OPEN_BETA);
    site.answers[JOIN] = () => {
      const joined = { ...OPEN_BETA, joined: true, can_join: false };
      site.answers[BETA] = () => json(joined);
      site.answers[LICENSES] = () => list(LICENSE);
      return json(joined);
    };
    open("/account/licenses");
    expect(await heading("Acme Beta")).toBeTruthy();
    expect(screen.getByText(/your license comes with it/i)).toBeTruthy();
    await press("Join the beta");
    expect(await heading("Acme Notes beta license")).toBeTruthy();
    expect(await screen.findByText("You're in this beta.")).toBeTruthy();
    expect(screen.queryByRole("button", { name: "Join the beta" })).toBeNull();
    expect(document.activeElement?.textContent).toBe("You're in this beta.");
    expect(callsTo(JOIN)).toHaveLength(1);
  });

  it.each([
    [{ status: "full" }, /is full/],
    [{ status: "closed" }, /by invitation only/],
    [{ status: "paused" }, /is paused/],
    [{ status: "open" }, /can't join this beta/],
    [{ status: "open", joined: true, needs_payment: true }, /isn't for sale at the moment/],
    [{ status: "paused", joined: true, needs_payment: true }, /You're in this beta. It's paused/],
    [{ status: "paused", joined: true }, /You're in this beta. It's paused/],
  ])("explains %o", async (state, text) => {
    signedIn();
    site.answers[BETA] = () => json({ ...OPEN_BETA, can_join: false, ...state });
    open("/account/licenses");
    expect(await screen.findByText(text)).toBeTruthy();
    expect(screen.queryByRole("button", { name: /join|get your/i })).toBeNull();
  });

  it("doesn't bother someone who has a license with a beta they can't join", async () => {
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    site.answers[BETA] = () => json({ ...OPEN_BETA, status: "closed", can_join: false });
    open("/account/licenses");
    await waitFor(() => expect(screen.queryByRole("status", { name: "" })?.textContent ?? "").not.toMatch(/loading/i));
    expect(screen.queryByText("Acme Beta")).toBeNull();
  });

  it("tells a member who has to pay to buy", async () => {
    signedIn();
    site.answers[BETA] = () => json({ ...OPEN_BETA, joined: true, can_join: false, needs_payment: true });
    site.answers[PRODUCTS] = () => json(SHOP);
    open("/account/licenses");
    expect(await screen.findByText(/buy your license to use it/i)).toBeTruthy();
    expect(screen.getByRole("button", { name: "Buy for $25.00" })).toBeTruthy();
  });

  it("gives a member the license they are missing", async () => {
    signedIn();
    site.answers[BETA] = () => json({ ...OPEN_BETA, joined: true });
    site.answers[JOIN] = () => json(OPEN_BETA);
    open("/account/licenses");
    await press("Get your license");
    expect(callsTo(JOIN)).toHaveLength(1);
  });

  it.each([
    [refuse(403, "email_not_verified"), /confirm your email address first/i],
    [refuse(403, "terms_required", "Accept the terms first."), /^Accept the terms first\.$/],
    [refuse(409, "conflict", "This beta is full."), /^This beta is full\.$/],
    [() => json({}, 500), /try again in a moment/i],
  ])("says why joining didn't work (%#)", async (answer, text) => {
    signedIn();
    site.answers[BETA] = () => json(OPEN_BETA);
    site.answers[JOIN] = answer;
    open("/account/licenses");
    await press("Join the beta");
    expect((await screen.findByRole("alert")).textContent).toMatch(text);
    expect(screen.getByRole("button", { name: "Join the beta" })).toBeTruthy();
  });
});

describe("buying", () => {
  it("opens the payment page, which comes back to the payments", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[CHECKOUT] = () => json({ id: "co-1", checkout_url: "https://pay.example.com/1" }, 201);
    open("/account/licenses");
    expect(await heading("Acme Pro")).toBeTruthy();
    await press("Buy for $25.00");
    expect(site.page.assign).toHaveBeenCalledWith("https://pay.example.com/1");
    expect(JSON.parse(callsTo(CHECKOUT)[0].body)).toEqual({ return_url: `${SITE}/account/payments` });
    // Until the browser has left, another press must not start a second purchase.
    await press("Opening the payment page…");
    expect(callsTo(CHECKOUT)).toHaveLength(1);
    act(() => void window.dispatchEvent(new Event("pageshow")));
    expect(screen.getByRole("button", { name: "Buy for $25.00" })).toBeTruthy();
  });

  it("comes back to the licenses when the payments are hidden", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[CHECKOUT] = () => json({ id: "co-1", checkout_url: "https://pay.example.com/1" }, 201);
    open("/account/licenses", { hide: ["payments"] });
    await press("Buy for $25.00");
    expect(JSON.parse(callsTo(CHECKOUT)[0].body)).toEqual({ return_url: `${SITE}/account/licenses` });
  });

  it.each([
    ["jpy", "Buy for ¥2,500"],
    ["isk", "Buy for ISK 25"],
    ["kwd", "Buy for KWD 2.500"],
  ])("counts %s as Stripe does", async (currency, name) => {
    signedIn();
    site.answers[PRODUCTS] = () => json({ ...SHOP, products: [{ ...SHOP.products[0], currency }] });
    open("/account/licenses");
    expect((await screen.findByRole("button", { name: /^Buy for/ })).textContent?.replace(/\s/g, " ")).toBe(name);
  });

  it("offers nothing to someone who can't buy", async () => {
    signedIn();
    site.answers[LICENSES] = () => list(LICENSE);
    site.answers[PRODUCTS] = () => json({ ...SHOP, can_buy: false, reason: "has_license" });
    open("/account/licenses");
    await heading("Acme Notes beta license");
    await waitFor(() => expect(callsTo(PRODUCTS)).toHaveLength(1));
    expect(screen.queryByText("Acme Pro")).toBeNull();
    expect(screen.queryByRole("alert")).toBeNull();
  });

  it("shows the license when the server finds a payment that this page didn't know of", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[CHECKOUT] = () => {
      site.answers[LICENSES] = () => list(LICENSE);
      site.answers[PRODUCTS] = () => json({ ...SHOP, can_buy: false, reason: "has_license" });
      return refuse(409, "has_license", "You already have a license for this app.")();
    };
    open("/account/licenses");
    await press("Buy for $25.00");
    expect(await heading("Acme Notes beta license")).toBeTruthy();
    expect(screen.getByText("You already have a license for this app.")).toBeTruthy();
    expect(screen.queryByText("You don't have a license yet.")).toBeNull();
    expect(screen.queryByRole("button", { name: /^Buy/ })).toBeNull();
    expect(document.activeElement?.textContent).toBe("You already have a license for this app.");
  });

  it("doesn't offer to pay again while a payment is being confirmed", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[`${CHECKOUT}co-1/`] = () => json({ id: "co-1", status: "open", created_at: "2026-12-05T12:00:00" });
    open("/account/licenses?checkout=co-1", { hide: ["payments"] });
    expect(await screen.findByText("You don't have a license yet.")).toBeTruthy();
    await waitFor(() => expect(screen.queryByText(/ways to get a license…/)).toBeNull());
    expect(screen.queryByRole("button", { name: /^Buy/ })).toBeNull();
    expect(screen.queryByText(/nothing to buy/)).toBeNull();
  });

  it("offers it again when the purchase ended without a payment", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[BETA] = () => json({ ...OPEN_BETA, joined: true, can_join: false, needs_payment: true });
    let answer: (response: Response) => void = () => undefined;
    site.answers[`${CHECKOUT}co-1/`] = () => new Promise<Response>((resolve) => (answer = resolve));
    open("/account/licenses?checkout=co-1", { hide: ["payments"] });
    expect(await screen.findByText("You're in this beta.")).toBeTruthy();
    expect(screen.queryByRole("button", { name: /^Buy/ })).toBeNull();
    answer(json({ id: "co-1", status: "expired", created_at: "2026-12-05T12:00:00" }));
    expect(await screen.findByRole("button", { name: "Buy for $25.00" })).toBeTruthy();
    expect(screen.getByText(/buy your license to use it/i)).toBeTruthy();
  });

  it("forgets an old refusal after joining the beta", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[BETA] = () => json(OPEN_BETA);
    site.answers[CHECKOUT] = refuse(409, "not_a_customer", "This app doesn't sell licenses to everyone yet.");
    site.answers[JOIN] = () => {
      site.answers[BETA] = () => json({ ...OPEN_BETA, joined: true, can_join: false, needs_payment: true });
      return json({});
    };
    open("/account/licenses");
    await press("Buy for $25.00");
    expect(await screen.findByText(/to everyone yet/)).toBeTruthy();
    expect(screen.queryByRole("button", { name: /^Buy/ })).toBeNull();
    await press("Join the beta");
    expect(await screen.findByRole("button", { name: "Buy for $25.00" })).toBeTruthy();
    expect(screen.queryByText(/to everyone yet/)).toBeNull();
  });

  it("offers one to someone whose license ended", async () => {
    signedIn();
    site.answers[LICENSES] = () =>
      list({ ...LICENSE, status: "disabled", expires_at: "2026-01-05T12:00:00" }, { ...LICENSE, key: "t", is_test: true });
    open("/account/licenses");
    expect(await screen.findByText("Ended Jan 5, 2026")).toBeTruthy();
    expect(await screen.findByText(/no beta to join and nothing to buy/)).toBeTruthy();
  });

  it("shows the new terms when they changed in the meantime", async () => {
    signedIn();
    site.answers[PRODUCTS] = () => json(SHOP);
    site.answers[CHECKOUT] = () => {
      site.answers[ME] = () => json({ ...CUSTOMER, terms: { ...TERMS, accepted: false } });
      return refuse(403, "terms_required")();
    };
    open("/account/licenses");
    await press("Buy for $25.00");
    expect(await heading("Terms and privacy")).toBeTruthy();
    expect(site.page.assign).not.toHaveBeenCalled();
  });
});

describe("coming back from the payment page", () => {
  const purchase = (status: string) => () => json({ id: "co-1", status, created_at: "2026-12-05T12:00:00" });
  const settle = (ms: number) => act(() => vi.advanceTimersByTimeAsync(ms));

  it("waits for the confirmation, then shows the payment", async () => {
    vi.useFakeTimers();
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = purchase("open");
    open("/account/payments?checkout=co-1");
    await settle(100);
    expect(screen.getByText("Confirming your payment…")).toBeTruthy();
    expect(screen.getByText(/don't have any payments/)).toBeTruthy();
    site.answers[`${CHECKOUT}co-1/`] = purchase("paid");
    site.answers[PAYMENTS] = () => list(PAYMENT);
    await settle(3100);
    expect(screen.getByText(/your payment is confirmed/i)).toBeTruthy();
    expect(screen.getByText("$25.00")).toBeTruthy();
    // Nobody pressed anything, so the focus stays where it was.
    expect(document.activeElement).toBe(document.body);
    expect(screen.getByRole("link", { name: "See your license" }).getAttribute("href")).toBe("/account/licenses");
    await settle(60_000);
    expect(callsTo(`${CHECKOUT}co-1/`)).toHaveLength(2);
  });

  it("stops asking after a minute and lets the customer ask again", async () => {
    vi.useFakeTimers();
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = purchase("open");
    open("/account/payments?checkout=co-1");
    await settle(100);
    await settle(61_000);
    expect(screen.getByText(/isn't confirmed yet/i)).toBeTruthy();
    const asked = callsTo(`${CHECKOUT}co-1/`).length;
    await settle(60_000);
    expect(callsTo(`${CHECKOUT}co-1/`)).toHaveLength(asked);
    site.answers[`${CHECKOUT}co-1/`] = purchase("paid");
    act(() => screen.getByRole("button", { name: "Check again" }).click());
    await settle(100);
    expect(screen.getByText(/your payment is confirmed/i)).toBeTruthy();
  });

  it("doesn't believe the address", async () => {
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = purchase("paid");
    open("/account/payments?checkout=co-1&canceled=1");
    expect(await screen.findByText(/your payment is confirmed/i)).toBeTruthy();
  });

  it.each([
    ["open", "&canceled=1", /haven't received a payment/],
    ["expired", "", /ended without a payment/],
    ["refunded", "", /was refunded/],
  ])("explains a purchase that is %s%s, until the customer closes it", async (status, canceled, text) => {
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = purchase(status);
    open(`/account/payments?checkout=co-1${canceled}&tab=a`);
    expect(await screen.findByText(text)).toBeTruthy();
    await press("Close");
    expect(screen.queryByText(text)).toBeNull();
    expect(document.activeElement?.textContent).toBe("Payments");
    expect(screen.getByText("address: /account/payments?tab=a")).toBeTruthy();
  });

  it("says when the purchase is someone else's", async () => {
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = () => json({}, 404);
    open("/account/payments?checkout=co-1");
    expect(await screen.findByText(/can't find this purchase/i)).toBeTruthy();
  });

  it("never says that a payment failed only because it couldn't ask", async () => {
    vi.useFakeTimers();
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = () => json({}, 400);
    open("/account/payments?checkout=co-1");
    await settle(100);
    await settle(61_000);
    expect(screen.getByText(/couldn't check your payment. You don't need to pay again/i)).toBeTruthy();
  });

  it("shows the outcome with the licenses when the payments are hidden", async () => {
    signedIn();
    site.answers[`${CHECKOUT}co-1/`] = purchase("paid");
    open("/account/licenses?checkout=co-1", { hide: ["payments"] });
    expect(await screen.findByText(/your payment is confirmed/i)).toBeTruthy();
    expect(screen.queryByRole("link", { name: "See your license" })).toBeNull();
    await waitFor(() => expect(callsTo(LICENSES)).toHaveLength(2));
  });
});

describe("payments", () => {
  it("lists payments and refunds", async () => {
    signedIn();
    const refund = { refund_timestamp: "2026-12-06T12:00:00" };
    site.answers[PAYMENTS] = () =>
      list(
        PAYMENT,
        { ...PAYMENT, id: "2", payment_status: "refunded", refund_amount: "25.00", ...refund, is_test: true },
        { ...PAYMENT, id: "3", payment_status: "partially_refunded", refund_amount: "5.00", ...refund, product_name: "" },
      );
    open("/account/payments");
    await screen.findAllByText("Acme Pro");
    const [paid, refunded, partly] = screen.getAllByText("Dec 5, 2026").map((date) => date.closest("li")!.textContent);
    expect(paid).toBe("Acme ProDec 5, 2026$25.00Paid");
    expect(refunded).toBe("Acme ProTestDec 5, 2026$25.00Refunded on Dec 6, 2026");
    expect(partly).toBe("LicenseDec 5, 2026$25.00$5.00 refunded on Dec 6, 2026");
  });
});

describe("downloads", () => {
  it("lists the newest builds with their files", async () => {
    signedIn();
    site.answers[DOWNLOADS] = () =>
      list(BUILD, {
        ...BUILD,
        id: "build-2",
        platform: "linux_deb",
        track: "beta",
        download_links: ["https://example.com/a%20b.deb", "https://example.com/%E0%A4%A.sig", "https://example.com/"],
      });
    open("/account/downloads");
    const [windows, linux] = await screen.findAllByRole("article");
    expect(within(windows).getByRole("heading", { name: "Windows 1.4.2" })).toBeTruthy();
    expect(within(windows).getByText("Client · x86_64 · Dec 4, 2026")).toBeTruthy();
    const link = within(windows).getByRole("link", { name: "Download Windows 1.4.2" });
    expect(link.getAttribute("href")).toBe("https://example.com/files/acme-1.4.2.exe");
    expect(within(windows).getByText("Faster start.")).toBeTruthy();
    expect(within(windows).getByText("SHA-256: abc123")).toBeTruthy();
    expect(within(linux).getByText("Beta")).toBeTruthy();
    expect(within(linux).getAllByRole("link").map((item) => item.textContent)).toEqual([
      "Download a b.deb",
      "Download %E0%A4%A.sig",
      "Download example.com",
      "Release page ↗",
    ]);
    expect(callsTo(DOWNLOADS)[0].query).toBe("?page=1&page_size=20&latest=true");
  });

  it("never links to anything but a web address", async () => {
    signedIn();
    site.answers[DOWNLOADS] = () =>
      list({ ...BUILD, download_links: ["javascript:alert(1)", 7, "http://"], release_link: "javascript:alert(2)" }, { ...BUILD, id: "2", download_links: null, release_link: "" });
    open("/account/downloads");
    const builds = await screen.findAllByRole("article");
    builds.forEach((build) => expect(within(build).queryAllByRole("link")).toHaveLength(0));
  });

  it("says when there is nothing", async () => {
    signedIn();
    open("/account/downloads");
    expect(await screen.findByText(/nothing to download yet/i)).toBeTruthy();
  });
});

describe("the terms", () => {
  const asks = (terms: object = {}) =>
    (site.answers[ME] = () => json({ ...CUSTOMER, terms: { ...TERMS, accepted: false, ...terms } }));
  const tick = async () => {
    for (const box of screen.getAllByRole("checkbox")) await userEvent.click(box);
  };

  it("come before anything else, and need both boxes", async () => {
    signedIn();
    asks({ accepted_before: false, held_licenses: 1 });
    site.answers[ACCEPT] = () => {
      asks({ accepted: true });
      return json({ ...TERMS });
    };
    open("/account/downloads", { extraPages: [{ path: "servers", label: "My servers", element: <p>Two servers</p> }] });
    expect(await heading("Terms and privacy")).toBeTruthy();
    expect(screen.getByText(/license is ready and waits/)).toBeTruthy();
    expect(screen.queryByRole("navigation")).toBeNull();
    expect(callsTo(DOWNLOADS)).toHaveLength(0);
    expect(screen.getByRole("link", { name: "terms (opens in a new tab)" }).getAttribute("href")).toBe(
      "https://example.com/terms",
    );
    const boxes = screen.getAllByRole<HTMLInputElement>("checkbox");
    expect(boxes.map((box) => box.checked)).toEqual([false, false]);
    await userEvent.click(boxes[0]);
    await press("Continue");
    expect(callsTo(ACCEPT)).toHaveLength(0);
    await userEvent.click(boxes[1]);
    await press("Continue");
    expect(await heading("Downloads")).toBeTruthy();
    expect(JSON.parse(callsTo(ACCEPT)[0].body)).toEqual({
      version: "1.0",
      accept_terms: true,
      confirm_adult_in_us: true,
    });
    expect(document.activeElement).not.toBe(document.body);
  });

  it("are LokSTEP's first and then the app's", async () => {
    signedIn();
    asks({ accepted_before: false, current: { ...TERMS.current, app_name: "" } });
    site.answers[ACCEPT] = ({ body }) => {
      const isLast = JSON.parse(body).version === "Acme 1.0";
      asks({
        accepted: isLast,
        accepted_before: false,
        current: { ...TERMS.current, version: "Acme 1.0", app_name: "Acme Notes" },
      });
      return json({ ...TERMS });
    };
    open("/account/downloads");
    expect(await heading("LokSTEP terms and privacy")).toBeTruthy();
    expect(screen.getByText(/Acme Notes uses LokSTEP for its accounts/)).toBeTruthy();
    await tick();
    await press("Continue");
    const next = await heading("Acme Notes terms and privacy");
    expect(document.activeElement).toBe(next);
    expect(screen.queryByText(/uses LokSTEP/)).toBeNull();
    expect(screen.getAllByRole<HTMLInputElement>("checkbox").map((box) => box.checked)).toEqual([false, false]);
    await tick();
    await press("Continue");
    expect(await heading("Downloads")).toBeTruthy();
    expect(callsTo(ACCEPT).map((call) => JSON.parse(call.body).version)).toEqual(["1.0", "Acme 1.0"]);
  });

  it("start over when a newer version came out", async () => {
    signedIn();
    asks();
    site.answers[ACCEPT] = () => {
      asks({ current: { ...TERMS.current, version: "2.0", terms_url: "https://example.com/terms-2" } });
      return json({ detail: "The terms changed." }, 409);
    };
    open("/account");
    expect(await screen.findByText(/our terms have changed/i)).toBeTruthy();
    await tick();
    await press("Continue");
    expect(await screen.findByText(/have just changed/i)).toBeTruthy();
    await waitFor(() =>
      expect(screen.getByRole("link", { name: /^terms/ }).getAttribute("href")).toBe("https://example.com/terms-2"),
    );
    expect(screen.getAllByRole<HTMLInputElement>("checkbox").map((box) => box.checked)).toEqual([false, false]);
  });

  it("keep the boxes when it doesn't work", async () => {
    signedIn();
    asks();
    site.answers[ACCEPT] = () => json({}, 500);
    open("/account");
    await heading("Terms and privacy");
    await tick();
    await press("Continue");
    expect((await screen.findByRole("alert")).textContent).toMatch(/try again/i);
    expect(screen.getAllByRole<HTMLInputElement>("checkbox").map((box) => box.checked)).toEqual([true, true]);
  });

  it("let the customer sign out instead", async () => {
    signedIn();
    asks();
    open("/account");
    await press("Sign out");
    expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  });

  it("aren't asked for before there are any", async () => {
    signedIn();
    asks({ current: null });
    site.answers[BETA] = () => json(NO_BETA);
    site.answers[PRODUCTS] = () => json(NOT_FOR_SALE);
    open("/account");
    expect(await heading("Licenses")).toBeTruthy();
  });
});
