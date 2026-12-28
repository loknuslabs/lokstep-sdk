import { useEffect, useState, type ReactNode } from "react";
import type { PortalCustomer } from "@loknuslabs/lokstep-sdk";
import { Alert, Button, CircularProgress, Stack, Typography } from "@mui/material";
import { Route, Routes } from "react-router";

import { accountFor, useStatus, type Account, type PortalSettings } from "./account";
import { PortalLayout } from "./PortalLayout";
import { AccountPage } from "./pages/AccountPage";
import { CallbackPage } from "./pages/CallbackPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { SignInPage } from "./pages/SignInPage";
import { View } from "./View";

/** A page of the site's own, in the portal's menu and behind its sign-in. */
export interface ExtraPage {
  /** Its address under the portal, for example "servers", or "servers/*" when it has pages of its own under it. */
  path: string;
  /** Its name in the menu. */
  label: string;
  element: ReactNode;
}

export interface LokStepPortalProps extends PortalSettings {
  extraPages?: ExtraPage[];
}

/** An app's customer portal. Mount it on a route that ends in "/*", inside the site's own theme and router. */
export function LokStepPortal({ extraPages = [], ...settings }: LokStepPortalProps) {
  const account = accountFor(settings);
  return (
    <Routes key={account.key}>
      <Route path="callback" element={<CallbackPage account={account} />} />
      <Route path="*" element={<Private account={account} extraPages={extraPages} />} />
    </Routes>
  );
}

interface PrivateProps {
  account: Account;
  extraPages: ExtraPage[];
}

function Private({ account, extraPages }: PrivateProps) {
  const status = useStatus(account);
  const [initial] = useState(status);
  if (status !== "signed-in") {
    return (
      <View key="sign-in" replaced={initial === "signed-in"}>
        <SignInPage account={account} ended={status === "ended"} />
      </View>
    );
  }
  return <SignedIn account={account} extraPages={extraPages} />;
}

function SignedIn({ account, extraPages }: PrivateProps) {
  const [customer, setCustomer] = useState<PortalCustomer>();
  const [failed, setFailed] = useState(false);
  const [attempt, setAttempt] = useState(1);
  const retried = attempt > 1;

  useEffect(() => {
    let current = true;
    account.customer().then(
      (loaded) => current && setCustomer(loaded),
      () => current && setFailed(true),
    );
    return () => {
      current = false;
    };
  }, [account, attempt]);

  if (failed) {
    const retry = () => {
      setFailed(false);
      setAttempt(attempt + 1);
    };
    return (
      <View key="failed" replaced={retried}>
        <Stack spacing={2} sx={{ alignItems: "flex-start", py: 4 }}>
          <Typography component="h1" variant="h4">
            Your account
          </Typography>
          <Alert severity="error">We couldn&apos;t load it. Try again in a moment.</Alert>
          <Stack direction="row" spacing={2}>
            <Button variant="contained" onClick={retry}>
              Try again
            </Button>
            <Button onClick={() => void account.signOut()}>Sign out</Button>
          </Stack>
        </Stack>
      </View>
    );
  }
  if (!customer) {
    return (
      <View key="loading" role="status" replaced={retried}>
        <Stack direction="row" spacing={2} sx={{ alignItems: "center", py: 4 }}>
          <CircularProgress size={24} aria-hidden />
          <span>Loading your account…</span>
        </Stack>
      </View>
    );
  }
  return (
    <PortalLayout account={account} customer={customer} extraPages={extraPages}>
      <View replaced={retried}>
        <Routes>
          <Route index element={<AccountPage customer={customer} />} />
          {extraPages.map(({ path, element }) => (
            <Route key={path} path={path} element={element} />
          ))}
          <Route path="*" element={<NotFoundPage home={account.home} />} />
        </Routes>
      </View>
    </PortalLayout>
  );
}
