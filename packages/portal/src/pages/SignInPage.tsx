import { useState } from "react";
import { Alert, Button, Stack, Typography } from "@mui/material";
import { useLocation } from "react-router";

import type { Account } from "../account";

/** What a visitor sees at any address of the portal. Signing in brings them back to that address. */
export function SignInPage({ account, ended }: { account: Account; ended: boolean }) {
  const { pathname, search, hash } = useLocation();
  return (
    <Stack spacing={2} sx={{ alignItems: "flex-start", py: 4 }}>
      <Typography component="h1" variant="h4">
        Your account
      </Typography>
      <Typography>
        {ended ? "Your sign-in has ended. Sign in again to continue." : "Sign in to see your account."}
      </Typography>
      <SignInButton account={account} returnTo={pathname + search + hash}>
        Sign in
      </SignInButton>
    </Stack>
  );
}

interface SignInButtonProps {
  account: Account;
  returnTo: string;
  children: string;
}

export function SignInButton({ account, returnTo, children }: SignInButtonProps) {
  const [failed, setFailed] = useState(false);
  const signIn = () => {
    setFailed(false);
    account.signIn(returnTo).catch(() => setFailed(true));
  };
  return (
    <>
      <Button variant="contained" onClick={signIn}>
        {children}
      </Button>
      {failed && (
        <Alert severity="error">
          We couldn&apos;t open the sign-in page. Check that your browser lets this site store data, then try again.
        </Alert>
      )}
    </>
  );
}
