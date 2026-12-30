import { createApiClient, type ApiClient } from "../client/create-api";
import { httpUrl, requiredText, type ResolvedConfig } from "../core/config";
import { LokSTEPError } from "../core/errors";
import type { components } from "../generated/schema";

/** The part of the browser's `Storage` that the portal uses. */
export type PortalStorage = Pick<Storage, "getItem" | "setItem" | "removeItem">;

export interface PortalOptions {
  /** The client id that LokSTEP gave this app's portal. It isn't a secret. */
  clientId: string;
  /** The page people come back to after signing in, exactly as registered in LokSTEP. */
  callbackUrl: string;
  /** The shared sign-in page. Only needed for local work and testing. */
  signInPage?: string;
  /**
   * Where the sign-in is kept. Defaults to `sessionStorage`, so it ends with the browser tab. Don't share one between
   * tabs: two that renew at the same moment can sign each other out.
   */
  storage?: PortalStorage;
}

type Schemas = components["schemas"];

export type PortalCustomer = Schemas["PortalMe"];
export type PortalTerms = Schemas["TermsStatus"];
export type PortalLicense = Schemas["PortalLicense"];
export type PortalDownload = Schemas["PortalDownload"];
export type PortalPayment = Schemas["PortalPayment"];
export type PortalBeta = Schemas["PortalBeta"];
export type PortalShop = Schemas["PortalShop"];
export type PortalCheckout = Schemas["PortalCheckout"];

/** One page of a list. `count` is how many there are on all pages. */
export interface PortalPage<T> {
  count: number;
  next?: string | null;
  previous?: string | null;
  results: T[];
}

/** Which page of a list. Pages start at 1 and have 20 entries unless `pageSize`, at most 100, says otherwise. */
export interface PortalPageOptions {
  page?: number;
  pageSize?: number;
}

interface PendingSignIn {
  state: string;
  verifier: string;
  returnTo?: string;
}

interface Tokens {
  accessToken: string;
  refreshToken: string;
}

/** Renewals in progress on this page, by the refresh token they use up. */
const renewals = new Map<string, Promise<Tokens>>();

/** The sign-in that each portal finished on this page. React calls an effect twice in development. */
const finishedSignIns = new Map<string, Promise<{ returnTo?: string }>>();

const signedOut = () => new LokSTEPError({ message: "You aren't signed in.", code: "signed_out" });

const signInFailed = (status?: number) =>
  new LokSTEPError({ message: "The sign-in didn't finish. Try again.", code: "sign_in_failed", status });

const hasStatus = (error: unknown, ...statuses: number[]) =>
  error instanceof LokSTEPError && error.status !== undefined && statuses.includes(error.status);

const pageQuery = ({ page, pageSize }: PortalPageOptions) => ({ page, page_size: pageSize });

function base64Url(bytes: Uint8Array): string {
  return btoa(String.fromCharCode(...bytes))
    .replaceAll("+", "-")
    .replaceAll("/", "_")
    .replaceAll("=", "");
}

const randomText = () => base64Url(crypto.getRandomValues(new Uint8Array(32)));

async function challengeFor(verifier: string): Promise<string> {
  return base64Url(new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(verifier))));
}

/** The page's address. The one-time code is taken out of the address bar and the browser history. */
function takePageAddress(): string {
  const address = location.href;
  const clean = new URL(address);
  clean.searchParams.delete("code");
  clean.searchParams.delete("state");
  history.replaceState(history.state, "", clean.pathname + clean.search + clean.hash);
  return address;
}

/**
 * One app's customer portal. People sign in on LokSTEP's shared page, so this site never sees a password, and the
 * tokens it gets back only work for this app.
 */
export class PortalModule {
  private readonly clientId: string;
  private readonly callbackUrl: string;
  private readonly signInPage: string;
  private readonly storageKey: string;
  private readonly customStorage?: PortalStorage;

  constructor(
    private readonly config: ResolvedConfig,
    options: PortalOptions,
  ) {
    this.clientId = requiredText(options.clientId, "clientId");
    this.callbackUrl = options.callbackUrl;
    httpUrl(this.callbackUrl, "callbackUrl");
    this.signInPage = httpUrl(options.signInPage ?? "https://lokstep.net/connect", "signInPage").href;
    this.customStorage = options.storage;
    this.storageKey = `lokstep.portal.${this.clientId}`;
  }

  /**
   * The address that starts a sign-in. Send the browser there in the same tab. `returnTo` is a path on this site,
   * which `finishSignIn` gives back.
   */
  async signInUrl({ returnTo }: { returnTo?: string } = {}): Promise<string> {
    if (returnTo !== undefined) {
      this.checkReturnTo(returnTo);
    }
    const pending: PendingSignIn = { state: randomText(), verifier: randomText(), returnTo };
    const url = new URL(this.signInPage);
    url.search = new URLSearchParams({
      client_id: this.clientId,
      redirect_uri: this.callbackUrl,
      state: pending.state,
      scope: "portal",
      response_type: "code",
      code_challenge: await challengeFor(pending.verifier),
      code_challenge_method: "S256",
    }).toString();
    this.write("pending", pending);
    return url.href;
  }

  /** Sends the browser to the shared sign-in page. */
  async signIn(options?: { returnTo?: string }): Promise<void> {
    location.assign(await this.signInUrl(options));
  }

  /**
   * Call it on the callback page. Without an `address` it reads the page's own, and removes the one-time code from
   * it. Calling it again on the same page gives the same result. After any error the person has to sign in again. The
   * code is `sign_in_failed` when LokSTEP refused, or when this tab didn't start the sign-in.
   */
  async finishSignIn(address?: string): Promise<{ returnTo?: string }> {
    if (address !== undefined) {
      return this.exchangeCode(address);
    }
    if (new URL(location.href).searchParams.has("code")) {
      finishedSignIns.set(this.storageKey, this.exchangeCode(takePageAddress()));
    }
    const finished = finishedSignIns.get(this.storageKey);
    if (!finished) {
      throw signInFailed();
    }
    return finished;
  }

  private async exchangeCode(address: string): Promise<{ returnTo?: string }> {
    const answer = new URL(address).searchParams;
    const code = answer.get("code");
    const pending = this.read<PendingSignIn>("pending");
    if (!code || !pending || answer.get("state") !== pending.state) {
      throw signInFailed();
    }
    this.remove("pending");
    try {
      const tokens = await this.requestTokens({
        grant_type: "authorization_code",
        code,
        redirect_uri: this.callbackUrl,
        code_verifier: pending.verifier,
      });
      this.write("tokens", tokens);
    } catch (error) {
      throw hasStatus(error, 400, 401) ? signInFailed((error as LokSTEPError).status) : error;
    }
    return { returnTo: pending.returnTo };
  }

  /**
   * Whether this tab holds a sign-in. The server may have ended it since: `me` finds out. False when the browser
   * blocks storage.
   */
  isSignedIn(): boolean {
    try {
      return this.tokens() !== null;
    } catch {
      return false;
    }
  }

  /** The signed-in customer. Throws code `signed_out` when nobody is signed in any more. */
  async me(): Promise<PortalCustomer> {
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/me/"));
    return data!;
  }

  /**
   * Records that the customer accepts the terms and privacy policy they were shown, and that they are 18 or over and
   * in the United States. Ask them for both. The answer holds the next text in `current`, LokSTEP's own and then the
   * app's, until `accepted` is true. Throws status 409 when `version` isn't the current one: load `me()` again.
   */
  async acceptTerms(confirmation: {
    version: string;
    acceptTerms: boolean;
    confirmAdultInUs: boolean;
  }): Promise<PortalTerms> {
    const body = {
      version: confirmation.version,
      accept_terms: confirmation.acceptTerms,
      confirm_adult_in_us: confirmation.confirmAdultInUs,
    };
    const { data } = await this.authorized((client) => client.POST("/api/v1/portal/terms/accept/", { body }));
    return data!;
  }

  /** The customer's own licenses for this app, newest first. */
  async licenses(options: PortalPageOptions = {}): Promise<PortalPage<PortalLicense>> {
    const params = { query: pageQuery(options) };
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/licenses/", { params }));
    return data!;
  }

  /** The builds the customer may download, newest first. `latest` keeps the newest one of each kind. */
  async downloads({
    latest,
    ...options
  }: PortalPageOptions & { latest?: boolean } = {}): Promise<PortalPage<PortalDownload>> {
    const params = { query: { ...pageQuery(options), latest } };
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/downloads/", { params }));
    return data!;
  }

  /** The customer's own completed and refunded payments for this app, newest first. */
  async payments(options: PortalPageOptions = {}): Promise<PortalPage<PortalPayment>> {
    const params = { query: pageQuery(options) };
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/payments/", { params }));
    return data!;
  }

  /** The app's beta and where the customer stands in it. */
  async beta(): Promise<PortalBeta> {
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/beta/"));
    return data!;
  }

  /**
   * Joins the app's open beta. Throws code `email_not_verified` or `terms_required` when the customer has to do that
   * first, and status 409 when the beta doesn't take anyone.
   */
  async joinBeta(): Promise<PortalBeta> {
    const { data } = await this.authorized((client) => client.POST("/api/v1/portal/beta/join/"));
    return data!;
  }

  /** What the app sells, and whether the customer can buy it. */
  async products(): Promise<PortalShop> {
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/products/"));
    return data!;
  }

  /**
   * Starts buying a license. Send the browser to `checkout_url`. It comes back to `returnUrl`, a page of this site,
   * with `checkout=<id>`, plus `canceled=1` when the customer left without paying. Believe only `checkout(id)`.
   */
  async startCheckout({ returnUrl }: { returnUrl: string }): Promise<Schemas["PortalCheckoutStarted"]> {
    const body = { return_url: returnUrl };
    const { data } = await this.authorized((client) => client.POST("/api/v1/portal/checkout/", { body }));
    return data!;
  }

  /** How a purchase of the customer ended. It is `open` until the payment is confirmed, usually within seconds. */
  async checkout(id: string): Promise<PortalCheckout> {
    const params = { path: { checkout_id: id } };
    const { data } = await this.authorized((client) => client.GET("/api/v1/portal/checkout/{checkout_id}/", { params }));
    return data!;
  }

  /**
   * Ends this app's sign-in. The person stays signed in to LokSTEP and to other apps. The sign-in is forgotten here
   * at once. If LokSTEP couldn't be told, this throws the reason.
   */
  async signOut(): Promise<void> {
    const tokens = this.tokens();
    if (!tokens) {
      return;
    }
    this.remove("tokens");
    finishedSignIns.delete(this.storageKey);
    const end = ({ accessToken }: Tokens) => this.clientWith(accessToken).POST("/api/v1/portal/sign-out/");
    try {
      await end(tokens);
    } catch (error) {
      if (!hasStatus(error, 401)) {
        throw error;
      }
      await this.endExpired(tokens, end);
    }
  }

  /** The access token had expired. The server needs a new one to end the sign-in, unless it has already ended. */
  private async endExpired(tokens: Tokens, end: (renewed: Tokens) => Promise<unknown>): Promise<void> {
    try {
      await end(await this.requestRenewal(tokens));
    } catch (error) {
      if (!hasStatus(error, 400, 401)) {
        throw error;
      }
    }
  }

  /** Makes a request as the customer. When the access token has expired, renews it and tries once more. */
  private async authorized<T>(request: (client: ApiClient) => Promise<T>): Promise<T> {
    const used = this.requireTokens();
    try {
      return await request(this.clientWith(used.accessToken));
    } catch (error) {
      if (!hasStatus(error, 401)) {
        throw error;
      }
    }
    const current = this.requireTokens();
    const renewed = current.accessToken === used.accessToken ? await this.renew(current) : current;
    try {
      return await request(this.clientWith(renewed.accessToken));
    } catch (error) {
      if (!hasStatus(error, 401)) {
        throw error;
      }
      if (this.tokens()?.accessToken === renewed.accessToken) {
        this.remove("tokens");
      }
      throw signedOut();
    }
  }

  /** A refresh token works once, so everything on the page that needs a new pair shares one renewal. */
  private requestRenewal({ refreshToken }: Tokens): Promise<Tokens> {
    let renewal = renewals.get(refreshToken);
    if (!renewal) {
      renewal = this.requestTokens({ grant_type: "refresh_token", refresh_token: refreshToken }).finally(() =>
        renewals.delete(refreshToken),
      );
      renewals.set(refreshToken, renewal);
    }
    return renewal;
  }

  private async renew(current: Tokens): Promise<Tokens> {
    let renewed: Tokens | undefined;
    try {
      renewed = await this.requestRenewal(current);
    } catch (error) {
      if (!hasStatus(error, 400, 401)) {
        throw error;
      }
    }
    // Meanwhile the person may have signed out, or another tab may have stored a newer pair.
    const stored = this.requireTokens();
    if (stored.refreshToken !== current.refreshToken) {
      return stored;
    }
    if (!renewed) {
      this.remove("tokens");
      throw signedOut();
    }
    this.write("tokens", renewed);
    return renewed;
  }

  private async requestTokens(
    form: Omit<Schemas["PortalTokenRequest"], "client_id">,
  ): Promise<Tokens> {
    const { data } = await this.clientWith().POST("/api/v1/portal-sign-in/token/", {
      body: { ...form, client_id: this.clientId },
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
    });
    return { accessToken: data!.access_token, refreshToken: data!.refresh_token };
  }

  /** Never the app's own credentials, and no cache, which would outlive the customer it belongs to. */
  private clientWith(accessToken?: string): ApiClient {
    return createApiClient({ ...this.config, apiKey: undefined, accessToken, cache: false });
  }

  private checkReturnTo(returnTo: string): void {
    const { origin } = new URL(this.callbackUrl);
    if (!returnTo.startsWith("/") || new URL(returnTo, origin).origin !== origin) {
      throw new Error("returnTo must be a path on this site that begins with '/'.");
    }
  }

  private tokens(): Tokens | null {
    return this.read<Tokens>("tokens");
  }

  private requireTokens(): Tokens {
    const tokens = this.tokens();
    if (!tokens) {
      throw signedOut();
    }
    return tokens;
  }

  private get storage(): PortalStorage {
    const storage = this.customStorage ?? globalThis.sessionStorage;
    if (!storage) {
      throw new Error("There is no sessionStorage here. Pass the portal a storage.");
    }
    return storage;
  }

  private read<T>(name: "pending" | "tokens"): T | null {
    return JSON.parse(this.storage.getItem(`${this.storageKey}.${name}`) ?? "null") as T | null;
  }

  private write(name: "pending" | "tokens", value: PendingSignIn | Tokens): void {
    this.storage.setItem(`${this.storageKey}.${name}`, JSON.stringify(value));
  }

  private remove(name: "pending" | "tokens"): void {
    this.storage.removeItem(`${this.storageKey}.${name}`);
  }
}
