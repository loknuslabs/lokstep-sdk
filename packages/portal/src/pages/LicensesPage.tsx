import { useCallback, useState } from "react";
import type { PortalLicense, PortalModule } from "@loknuslabs/lokstep-sdk";
import { Stack, Typography } from "@mui/material";
import { useSearchParams } from "react-router";

import type { Account } from "../account";
import { Loaded, PAGE_SIZE, Pages } from "../Loaded";
import { useRequest } from "../useRequest";
import { CheckoutNotice } from "./CheckoutNotice";
import { LicenseCard } from "./LicenseCard";
import { Offers } from "./Offers";

interface LicensesPageProps {
  account: Account;
  appName: string;
  /** The page that a purchase comes back to. */
  checkoutPage: string;
  onTermsRequired: () => void;
}

/** Whether this license leaves nothing to look for. An ended one does. */
const isUsable = ({ status, is_test }: PortalLicense) =>
  !is_test && (status === "active" || status === "terms_required");

const loadOffers = (portal: PortalModule) => Promise.all([portal.beta(), portal.products()]);

export function LicensesPage({ account, appName, checkoutPage, onTermsRequired }: LicensesPageProps) {
  const [page, setPage] = useState(1);
  const licenses = useRequest(
    account,
    useCallback((portal: PortalModule) => portal.licenses({ page, pageSize: PAGE_SIZE }), [page]),
  );
  const offers = useRequest(account, loadOffers);
  const { refresh: refreshLicenses } = licenses;
  const { refresh: refreshOffers } = offers;
  const refresh = useCallback(() => {
    refreshLicenses();
    refreshOffers();
  }, [refreshLicenses, refreshOffers]);
  const [query] = useSearchParams();
  const [unpaid, setUnpaid] = useState(false);
  const markUnpaid = useCallback(() => setUnpaid(true), []);
  // Someone who comes back from paying must not be offered to pay again.
  const mayHavePaid = query.has("checkout") && !query.has("canceled") && !unpaid;

  return (
    <Stack spacing={2}>
      <CheckoutNotice account={account} onPaid={refresh} onUnpaid={markUnpaid}>
        <Typography component="h1" variant="h4">
          Licenses
        </Typography>
      </CheckoutNotice>
      <Loaded request={licenses} what="your licenses">
        {({ count, results }) => (
          <Stack spacing={2}>
            {count === 0 && <Typography>You don&apos;t have a license yet.</Typography>}
            {results.map((license, index) => (
              <LicenseCard key={license.key || index} license={license} appName={appName} />
            ))}
            <Pages count={count} page={page} onChange={setPage} />
          </Stack>
        )}
      </Loaded>
      {licenses.data && (
        <Loaded request={offers} what="the ways to get a license">
          {([beta, shop]) => (
            <Offers
              account={account}
              beta={beta}
              shop={shop}
              hasLicense={page > 1 || licenses.data!.results.some(isUsable)}
              canPay={!mayHavePaid}
              checkoutPage={checkoutPage}
              onChange={refresh}
              onTermsRequired={onTermsRequired}
            />
          )}
        </Loaded>
      )}
    </Stack>
  );
}
