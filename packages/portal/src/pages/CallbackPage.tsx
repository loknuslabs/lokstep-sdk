import { useEffect, useState } from "react";
import { Alert, Stack, Typography } from "@mui/material";
import { useNavigate } from "react-router";

import type { Account } from "../account";
import { SignInButton } from "./SignInPage";

/** Where the shared sign-in page sends people back to. It finishes the sign-in and moves on. */
export function CallbackPage({ account }: { account: Account }) {
  const navigate = useNavigate();
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    let current = true;
    account.finishSignIn().then(
      ({ returnTo }) => current && navigate(returnTo ?? account.home, { replace: true }),
      () => {
        if (!current) return;
        // Someone who is signed in already has nothing to finish, for example after pressing Back.
        if (account.status() === "signed-in") navigate(account.home, { replace: true });
        else setFailed(true);
      },
    );
    return () => {
      current = false;
    };
  }, [account, navigate]);

  if (!failed) {
    return (
      <Typography role="status" sx={{ py: 4 }}>
        Signing you in…
      </Typography>
    );
  }
  return (
    <Stack spacing={2} sx={{ alignItems: "flex-start", py: 4 }}>
      <Typography component="h1" variant="h4">
        Your account
      </Typography>
      <Alert severity="error">The sign-in didn&apos;t finish.</Alert>
      <SignInButton account={account} returnTo={account.home}>
        Sign in again
      </SignInButton>
    </Stack>
  );
}
