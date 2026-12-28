import type { PortalTerms } from "@loknuslabs/lokstep-sdk";
import { LokSTEPError } from "@loknuslabs/lokstep-sdk";
import { Alert, Box, Button, Checkbox, FormControlLabel, Link, Stack, Typography } from "@mui/material";
import { useState } from "react";

import type { Account } from "../account";
import { useAction } from "../useRequest";

interface TermsPageProps {
  account: Account;
  terms: PortalTerms;
  current: NonNullable<PortalTerms["current"]>;
  /** Called when the answer about the terms may have changed. */
  onChange: () => void;
}

/** What a customer sees before anything else until they accept the current terms. */
export function TermsPage({ account, terms, current, onChange }: TermsPageProps) {
  const [changed, setChanged] = useState(false);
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
      <Typography component="h1" variant="h4">
        Terms and privacy
      </Typography>
      <Typography>
        {terms.accepted_before
          ? "Our terms have changed. Please read and accept them to continue."
          : "Please read and accept our terms to continue."}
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
                I accept the <Document href={current.terms_url}>terms</Document> and the{" "}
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
