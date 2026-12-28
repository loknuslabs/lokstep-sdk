import { useState } from "react";
import type { PortalLicense } from "@loknuslabs/lokstep-sdk";
import { Alert, Box, Button, Chip, Paper, Stack, Typography } from "@mui/material";

import { day, dayOrToday, isPast, trackName } from "../format";
import { TestMark } from "./TestMark";

const TYPES: Record<string, string> = {
  trial: "free trial",
  beta: "beta license",
  development: "development license",
};

const STATUSES = {
  active: { label: "Active", color: "success" },
  expired: { label: "Expired", color: "default" },
  disabled: { label: "Disabled", color: "default" },
  terms_required: { label: "Waiting for the terms", color: "default" },
} as const;

export function LicenseCard({ license, appName }: { license: PortalLicense; appName: string }) {
  const status = STATUSES[license.status];
  return (
    <Paper component="article" variant="outlined" sx={{ p: 2 }}>
      <Stack spacing={1.5}>
        <Stack direction="row" useFlexGap spacing={1} sx={{ alignItems: "center", flexWrap: "wrap" }}>
          <Typography component="h2" variant="h6" sx={{ overflowWrap: "anywhere" }}>
            {appName} {TYPES[license.license_type] ?? "license"}
          </Typography>
          <Chip label={status.label} color={status.color} size="small" />
          <TestMark of={license} />
        </Stack>
        {license.key && <LicenseKey value={license.key} />}
        <Typography>
          {license.expires_at
            ? `${isPast(license.expires_at) ? "Ended" : "Ends"} ${day(license.expires_at)}`
            : "Doesn't end"}
        </Typography>
        <Machines license={license} />
      </Stack>
    </Paper>
  );
}

/** The key is hidden at first, so it doesn't end up in a screenshot or on a shared screen by accident. */
function LicenseKey({ value }: { value: string }) {
  const [shown, setShown] = useState(false);
  const [copied, setCopied] = useState<"yes" | "failed">();
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(value);
      setCopied("yes");
    } catch {
      setShown(true);
      setCopied("failed");
    }
  };
  return (
    <Box>
      <Stack direction="row" useFlexGap spacing={1} sx={{ alignItems: "center", flexWrap: "wrap" }}>
        <Box component="code" sx={{ overflowWrap: "anywhere" }}>
          {shown ? value : `Key ending in ${value.slice(-4)}`}
        </Box>
        <Button size="small" onClick={() => setShown(!shown)}>
          {shown ? "Hide key" : "Show key"}
        </Button>
        <Button size="small" onClick={() => void copy()}>
          Copy key
        </Button>
        <Typography component="span" variant="body2" role="status">
          {copied === "yes" && "Copied"}
        </Typography>
      </Stack>
      {copied === "failed" && (
        <Alert severity="info">Your browser didn&apos;t allow copying. Select the key and copy it yourself.</Alert>
      )}
    </Box>
  );
}

function Machines({ license: { channels, machines } }: { license: PortalLicense }) {
  return (
    <Box>
      <Typography component="h3" variant="subtitle2">
        Machines
      </Typography>
      {channels.map(({ channel, used, limit }) => (
        <Typography key={channel} variant="body2">
          {trackName(channel)}: {limit === null ? `${used}, no limit` : `${used} of ${limit}`}
        </Typography>
      ))}
      {machines.length === 0 ? (
        <Typography variant="body2" color="textSecondary">
          None yet. A machine appears here once you use this license on it.
        </Typography>
      ) : (
        <Box component="ul" sx={{ m: 0, mt: 1, p: 0, listStyle: "none" }}>
          {machines.map((machine) => (
            <Typography
              component="li"
              variant="body2"
              key={`${machine.id} ${machine.channel} ${machine.activated_at}`}
              sx={{ display: "flex", flexWrap: "wrap", columnGap: 2 }}
            >
              <code>{machine.id}</code>
              <span>{trackName(machine.channel)}</span>
              <span>{machine.is_blocked ? "Blocked" : `Last used ${dayOrToday(machine.last_seen)}`}</span>
            </Typography>
          ))}
        </Box>
      )}
    </Box>
  );
}
