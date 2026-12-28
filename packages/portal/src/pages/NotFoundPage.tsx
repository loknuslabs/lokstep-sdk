import { Link, Stack, Typography } from "@mui/material";
import { Link as RouterLink } from "react-router";

export function NotFoundPage({ home }: { home: string }) {
  return (
    <Stack spacing={2} sx={{ alignItems: "flex-start" }}>
      <Typography component="h1" variant="h4">
        Page not found
      </Typography>
      <Link component={RouterLink} to={home}>
        Go to your account
      </Link>
    </Stack>
  );
}
