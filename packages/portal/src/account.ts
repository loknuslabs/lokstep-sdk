import { useSyncExternalStore } from "react";
import { LokSTEP, LokSTEPError, type PortalModule } from "@loknuslabs/lokstep-sdk";

/** Which app this is, and where its portal is on the site. Give the portal and the header the same settings. */
export interface PortalSettings {
  /** The app's id in LokStep. */
  applicationId: string;
  /** The client id that LokStep gave this app's portal. It isn't a secret. */
  clientId: string;
  /** Where the portal is on the site, for example "/account". */
  basePath: string;
  /** Another LokStep API. Only for local work and testing. */
  apiUrl?: string;
  /** Another shared sign-in page. Only for local work and testing. */
  signInPage?: string;
}

/** `ended` means the sign-in stopped working, not that the person signed out. */
type Status = "signed-in" | "signed-out" | "ended";

/** One app's sign-in, shared by everything on the page that shows it. */
export class Account {
  /** The portal's address without a slash at the end. Empty when the portal is the whole site. */
  readonly base: string;
  /** Where the customer changes their password and two-factor sign-in. */
  readonly securityUrl: string;
  private readonly settings: PortalSettings;
  private opened?: PortalModule;
  private readonly listeners = new Set<() => void>();
  private ended = false;

  /** `key` tells accounts apart. `settings.basePath` has no slash at the end. */
  constructor(
    readonly key: string,
    settings: PortalSettings,
  ) {
    this.settings = settings;
    this.base = settings.basePath;
    this.securityUrl = new URL("/app/security", settings.signInPage ?? "https://lokstep.net").href;
  }

  /** Made on first use, because a server that renders the page has no address to come back to. */
  private get portal(): PortalModule {
    const { applicationId, clientId, apiUrl, signInPage } = this.settings;
    this.opened ??= new LokSTEP({ applicationId, baseUrl: apiUrl }).portal({
      clientId,
      callbackUrl: `${location.origin}${this.base}/callback`,
      signInPage,
    });
    return this.opened;
  }

  get home(): string {
    return this.base || "/";
  }

  readonly subscribe = (listener: () => void) => {
    // The Back button can bring this page back as it was, from before a sign-out on another page.
    const restored = (event: PageTransitionEvent) => {
      if (event.persisted) listener();
    };
    this.listeners.add(listener);
    window.addEventListener("pageshow", restored);
    return () => {
      this.listeners.delete(listener);
      window.removeEventListener("pageshow", restored);
    };
  };

  readonly status = (): Status => {
    if (this.portal.isSignedIn()) return "signed-in";
    return this.ended ? "ended" : "signed-out";
  };

  /** Leaves for the shared sign-in page. */
  signIn(returnTo: string): Promise<void> {
    return this.portal.signIn({ returnTo });
  }

  async finishSignIn(): Promise<{ returnTo?: string }> {
    const result = await this.portal.finishSignIn();
    this.ended = false;
    this.changed();
    return result;
  }

  /** The full address of one of the portal's pages. */
  addressOf(page: string): string {
    return `${location.origin}${this.base}/${page}`;
  }

  /** Asks for something as the customer. When the sign-in turns out to have ended, everything on the page hears it. */
  async request<T>(ask: (portal: PortalModule) => Promise<T>): Promise<T> {
    try {
      return await ask(this.portal);
    } catch (error) {
      if (error instanceof LokSTEPError && error.code === "signed_out" && !this.portal.isSignedIn()) {
        this.ended = true;
        this.changed();
      }
      throw error;
    }
  }

  async signOut(): Promise<void> {
    const told = this.portal.signOut();
    // The SDK has forgotten the sign-in by now, so the page doesn't wait for the server.
    this.ended = false;
    this.changed();
    // When the server can't be told, nobody holds the tokens any more, and they expire there.
    await told.catch(() => undefined);
  }

  private changed(): void {
    this.listeners.forEach((listener) => listener());
  }
}

const accounts = new Map<string, Account>();

/** The page's one account for these settings, so the site's header and the portal always agree. */
export function accountFor({ applicationId, clientId, basePath, apiUrl, signInPage }: PortalSettings): Account {
  if (!basePath.startsWith("/")) {
    throw new Error('basePath must be a path on this site that begins with "/".');
  }
  const base = basePath.replace(/\/+$/, "");
  const key = JSON.stringify([applicationId, clientId, base, apiUrl, signInPage]);
  let account = accounts.get(key);
  if (!account) {
    account = new Account(key, { applicationId, clientId, basePath: base, apiUrl, signInPage });
    accounts.set(key, account);
  }
  return account;
}

export function useStatus(account: Account): Status {
  return useSyncExternalStore(account.subscribe, account.status, () => "signed-out");
}

/** For the site's own header: whether to show "Account" or "Sign in". Link both to the portal. */
export function useLokStepAccount(settings: PortalSettings): { isSignedIn: boolean } {
  return { isSignedIn: useStatus(accountFor(settings)) === "signed-in" };
}
