import { useCallback, useEffect, useRef, useState } from "react";
import { LokSTEPError, type PortalModule } from "@loknuslabs/lokstep-sdk";

import type { Account } from "./account";

export interface Loadable<T> {
  /** Stays while a newer answer is on its way. */
  data?: T;
  failed: boolean;
  /** True once someone pressed a button to ask for it again. */
  retried: boolean;
  /** For that button. */
  retry: () => void;
  /** Asks again without anyone having pressed for it, so the keyboard focus stays where it is. */
  refresh: () => void;
}

/** Loads something for the customer. `request` must keep its identity until something else is asked for. */
export function useRequest<T>(account: Account, request: (portal: PortalModule) => Promise<T>): Loadable<T> {
  const [state, setState] = useState<{ data?: T; failed: boolean; retried: boolean; attempt: number }>({
    failed: false,
    retried: false,
    attempt: 1,
  });
  const { data, failed, retried, attempt } = state;

  useEffect(() => {
    let current = true;
    account.request(request).then(
      (loaded) => current && setState((before) => ({ ...before, data: loaded, failed: false })),
      () => current && setState((before) => ({ ...before, failed: true })),
    );
    return () => {
      current = false;
    };
  }, [account, request, attempt]);

  const refresh = useCallback(
    () => setState((before) => ({ ...before, failed: false, attempt: before.attempt + 1 })),
    [],
  );
  const retry = useCallback(() => {
    setState((before) => ({ ...before, retried: true }));
    refresh();
  }, [refresh]);
  return { data, failed, retried, retry, refresh };
}

/** Runs what a button does, once at a time. `error` is what to tell the customer when it was refused. */
export function useAction(action: () => Promise<void>, onTermsRequired?: () => void) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string>();
  const running = useRef(false);

  const run = async () => {
    if (running.current) return;
    running.current = true;
    setBusy(true);
    setError(undefined);
    try {
      await action();
    } catch (reason) {
      setError(refusal(reason));
      if (codeOf(reason) === "terms_required") onTermsRequired?.();
    } finally {
      running.current = false;
      setBusy(false);
    }
  };
  return { run, busy, error };
}

const codeOf = (reason: unknown) => (reason instanceof LokSTEPError ? reason.code : undefined);

function refusal(reason: unknown): string {
  if (codeOf(reason) === "email_not_verified") {
    return "Confirm your email address first. Use the link in the email we sent you, then try again.";
  }
  // The server explains these two in words meant for the customer.
  if (reason instanceof LokSTEPError && (reason.status === 403 || reason.status === 409)) return reason.message;
  return "That didn't work. Try again in a moment.";
}
