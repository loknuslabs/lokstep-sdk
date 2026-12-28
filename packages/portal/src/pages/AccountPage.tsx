import type { PortalCustomer } from "@loknuslabs/lokstep-sdk";
import { Box, Stack, Typography } from "@mui/material";

export function AccountPage({ customer }: { customer: PortalCustomer }) {
  const name = [customer.first_name, customer.last_name].filter(Boolean).join(" ");
  return (
    <Stack spacing={2}>
      <Typography component="h1" variant="h4">
        Your account
      </Typography>
      <Box component="dl" sx={{ m: 0 }}>
        {name && <Detail label="Name">{name}</Detail>}
        <Detail label="Email">{customer.email}</Detail>
      </Box>
      {!customer.email_verified && (
        <Typography>Your email address isn&apos;t confirmed yet. Use the link in the email we sent you.</Typography>
      )}
      <Typography color="textSecondary">
        To change your password or two-factor sign-in, open Security in the menu.
      </Typography>
    </Stack>
  );
}

function Detail({ label, children }: { label: string; children: string }) {
  return (
    <Box sx={{ mb: 1.5 }}>
      <Typography component="dt" variant="body2" color="textSecondary">
        {label}
      </Typography>
      <Typography component="dd" sx={{ m: 0, overflowWrap: "anywhere" }}>
        {children}
      </Typography>
    </Box>
  );
}
