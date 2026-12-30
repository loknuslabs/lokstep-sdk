import type { PortalTerms } from "@loknuslabs/lokstep-sdk";
import { LokSTEPError } from "@loknuslabs/lokstep-sdk";
import { Alert, Box, Button, Checkbox, FormControlLabel, Link, Stack, Typography } from "@mui/material";
import { useEffect, useRef, useState } from "react";

import type { Account } from "../account";
import { useAction } from "../useRequest";

interface TermsPageProps {
  account: Account;
  appName: string;
  terms: PortalTerms;
  /** LokSTEP before 1.11.0 has one text for every app, and doesn't say whose it is. */
  current: NonNullable<PortalTerms["current"]> & { app_name?: string };
  /** Called when the answer about the terms may have changed. */
  onChange: () => void;
}

/** What a customer sees before anything else until they accept LokSTEP's terms and then the app's. */
export function TermsPage({ account, appName, terms, current, onChange }: TermsPageProps) {
  const [changed, setChanged] = useState(false);
  const heading = useRef<HTMLHeadingElement>(null);
  const shown = useRef(current.version);
  useEffect(() => {
    if (shown.current === current.version) return;
    shown.current = current.version;
    // The button that was pressed went away with the text before it.
    heading.current?.focus();
  }, [current.version]);
  const owner = current.app_name === undefined ? "" : current.app_name || "LokSTEP";
  const accept = useAction(async () => {
    try {
      // The form can't be sent before both boxes are ticked.
      const confirmation = { version: current.version, acceptTerms: true, confirmAdultInUs: true };
      await account.request((portal) => portal.acceptTerms(confirmation));
      setChanged(false);
    } catch (error) {
      if (!(error instanceof LokSTEPError && error.status === 409)) throw error;
      setChanged(true);
    }
    onChange();
  });

  return (
    <Stack spacing={2} sx={{ alignItems: "flex-start", py: 4 }}>
      <Typography ref={heading} component="h1" variant="h4" tabIndex={-1} sx={{ outline: "none" }}>
        {owner ? `${owner} terms and privacy` : "Terms and privacy"}
      </Typography>
      <Typography>
        {terms.accepted_before
          ? `${owner ? `The ${owner}` : "Our"} terms have changed. Please read and accept them to continue.`
          : `Please read and accept ${owner ? `the ${owner}` : "our"} terms to continue.`}
        {current.app_name === "" && ` ${appName} uses LokSTEP for its accounts and licenses.`}
        {terms.held_licenses > 0 && " Your license is ready and waits for this."}
      </Typography>
      {/* A new version starts with empty boxes. */}
      <Box
        component="form"
        key={current.version}
        onSubmit={(event) => {
          event.preventDefault();
          void accept.run();
        }}
      >
        <Stack spacing={1} sx={{ alignItems: "flex-start" }}>
          <FormControlLabel
            required
            control={<Checkbox />}
            label={
              <>
                I accept the {owner && `${owner} `}
                <Document href={current.terms_url}>terms</Document> and the{" "}
                <Document href={current.privacy_url}>privacy policy</Document>.
              </>
            }
          />
          <FormControlLabel required control={<Checkbox />} label="I am 18 or over, and in the United States." />
          <Stack direction="row" spacing={2} sx={{ pt: 1 }}>
            <Button type="submit" variant="contained">
              {accept.busy ? "Saving…" : "Continue"}
            </Button>
            <Button onClick={() => void account.signOut()}>Sign out</Button>
          </Stack>
        </Stack>
      </Box>
      {changed && <Alert severity="info">The terms have just changed. Please read the new version.</Alert>}
      {accept.error && <Alert severity="error">{accept.error}</Alert>}
    </Stack>
  );
}

function Document({ href, children }: { href: string; children: string }) {
  return (
    <Link href={href} target="_blank" rel="noopener" aria-label={`${children} (opens in a new tab)`}>
      {children} ↗
    </Link>
  );
}
