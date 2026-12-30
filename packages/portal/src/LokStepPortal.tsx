import { useState, type ReactNode } from "react";
import type { PortalModule } from "@loknuslabs/lokstep-sdk";
import { Alert, Button, Stack, Typography } from "@mui/material";
import { Navigate, Route, Routes } from "react-router";

import { accountFor, useStatus, type Account, type PortalSettings } from "./account";
import { Loading } from "./Loaded";
import { PortalLayout } from "./PortalLayout";
import { AccountPage } from "./pages/AccountPage";
import { CallbackPage } from "./pages/CallbackPage";
import { DownloadsPage } from "./pages/DownloadsPage";
import { LicensesPage } from "./pages/LicensesPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { PaymentsPage } from "./pages/PaymentsPage";
import { SignInPage } from "./pages/SignInPage";
import { TermsPage } from "./pages/TermsPage";
import { useRequest } from "./useRequest";
import { View } from "./View";

/** A page of the site's own, in the portal's menu and behind its sign-in. */
export interface ExtraPage {
  /** Its address under the portal, for example "servers", or "servers/*" when it has pages of its own under it. */
  path: string;
  /** Its name in the menu. */
  label: string;
  element: ReactNode;
}

const SECTIONS = ["licenses", "downloads", "payments"] as const;
const LABELS = { licenses: "Licenses", downloads: "Downloads", payments: "Payments" };
const PROFILE = "profile";

/** A part of the portal that a site can leave out. */
export type Section = (typeof SECTIONS)[number];

export interface LokStepPortalProps extends PortalSettings {
  /** Leaves sections out of the menu, and their addresses too. */
  hide?: Section[];
  extraPages?: ExtraPage[];
}

/** An app's customer portal. Mount it on a route that ends in "/*", inside the site's own theme and router. */
export function LokStepPortal({ hide = [], extraPages = [], ...settings }: LokStepPortalProps) {
  const account = accountFor(settings);
  return (
    <Routes key={account.key}>
      <Route path="callback" element={<CallbackPage account={account} />} />
      <Route path="*" element={<Private account={account} hide={hide} extraPages={extraPages} />} />
    </Routes>
  );
}

interface PrivateProps {
  account: Account;
  hide: Section[];
  extraPages: ExtraPage[];
}

function Private({ account, hide, extraPages }: PrivateProps) {
  const status = useStatus(account);
  const [initial] = useState(status);
  if (status !== "signed-in") {
    return (
      <View key="sign-in" replaced={initial === "signed-in"}>
        <SignInPage account={account} ended={status === "ended"} />
      </View>
    );
  }
  return <SignedIn account={account} hide={hide} extraPages={extraPages} />;
}

const loadCustomer = (portal: PortalModule) => portal.me();

function SignedIn({ account, hide, extraPages }: PrivateProps) {
  const { data: customer, failed, retried, retry } = useRequest(account, loadCustomer);

  if (failed) {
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
        <Loading>Loading your account…</Loading>
      </View>
    );
  }
  const { terms } = customer;
  if (terms.current && !terms.accepted) {
    return (
      <View key="terms" replaced={retried}>
        <TermsPage
          account={account}
          appName={customer.app.name}
          terms={terms}
          current={terms.current}
          onChange={retry}
        />
      </View>
    );
  }

  const shown = SECTIONS.filter((section) => !hide.includes(section));
  const pages: Record<Section, ReactNode> = {
    licenses: (
      <LicensesPage
        account={account}
        appName={customer.app.name}
        checkoutPage={hide.includes("payments") ? "licenses" : "payments"}
        onTermsRequired={retry}
      />
    ),
    downloads: <DownloadsPage account={account} />,
    payments: (
      <PaymentsPage account={account} licenses={hide.includes("licenses") ? undefined : `${account.base}/licenses`} />
    ),
  };
  const menu = [
    ...shown.map((section) => ({ path: section, label: LABELS[section] })),
    { path: PROFILE, label: "Account" },
    ...extraPages,
  ];
  return (
    <PortalLayout key="pages" account={account} customer={customer} menu={menu}>
      <View replaced={retried}>
        <Routes>
          <Route index element={<Navigate to={`${account.base}/${menu[0].path}`} replace />} />
          {shown.map((section) => (
            <Route key={section} path={section} element={pages[section]} />
          ))}
          <Route path={PROFILE} element={<AccountPage customer={customer} />} />
          {extraPages.map(({ path, element }) => (
            <Route key={path} path={path} element={element} />
          ))}
          <Route path="*" element={<NotFoundPage home={account.home} />} />
        </Routes>
      </View>
    </PortalLayout>
  );
}
