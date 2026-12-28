import { useCallback, useState } from "react";
import type { PortalDownload, PortalModule } from "@loknuslabs/lokstep-sdk";
import { Box, Button, Chip, Paper, Stack, Typography } from "@mui/material";

import type { Account } from "../account";
import { day, trackName } from "../format";
import { Loaded, PAGE_SIZE, Pages } from "../Loaded";
import { useRequest } from "../useRequest";

const PLATFORMS: Record<string, string> = {
  macos_silicon: "macOS (Apple silicon)",
  macos_intel: "macOS (Intel)",
  windows: "Windows",
  linux_arch: "Linux (Arch)",
  linux_deb: "Linux (Debian, Ubuntu)",
  linux: "Linux",
  web: "Web",
  android: "Android",
  ios: "iOS",
  docker: "Docker",
};

const COMPONENTS: Record<string, string> = { server: "Server", client: "Client" };

export function DownloadsPage({ account }: { account: Account }) {
  const [page, setPage] = useState(1);
  const builds = useRequest(
    account,
    useCallback((portal: PortalModule) => portal.downloads({ latest: true, page, pageSize: PAGE_SIZE }), [page]),
  );
  return (
    <Stack spacing={2}>
      <Typography component="h1" variant="h4">
        Downloads
      </Typography>
      <Loaded request={builds} what="your downloads">
        {({ count, results }) => (
          <Stack spacing={2}>
            {count === 0 && (
              <Typography>There&apos;s nothing to download yet. Some downloads need a license first.</Typography>
            )}
            {results.map((build) => (
              <Build key={build.id} build={build} />
            ))}
            <Pages count={count} page={page} onChange={setPage} />
          </Stack>
        )}
      </Loaded>
    </Stack>
  );
}

function Build({ build }: { build: PortalDownload }) {
  const platform = PLATFORMS[build.platform] ?? build.platform;
  const details = [COMPONENTS[build.component], build.architecture, day(build.released_at)].filter(Boolean);
  const files = webAddresses(build.download_links);
  const [releasePage] = webAddresses([build.release_link]);
  return (
    <Paper component="article" variant="outlined" sx={{ p: 2 }}>
      <Stack spacing={1}>
        <Stack direction="row" useFlexGap spacing={1} sx={{ alignItems: "center", flexWrap: "wrap" }}>
          <Typography component="h2" variant="h6">
            {platform} {build.version_number}
          </Typography>
          {build.track !== "stable" && <Chip label={trackName(build.track)} size="small" />}
        </Stack>
        <Typography variant="body2" color="textSecondary">
          {details.join(" · ")}
        </Typography>
        <Stack direction="row" useFlexGap spacing={1} sx={{ flexWrap: "wrap" }}>
          {files.map((address) => {
            const file = files.length > 1 ? fileName(address) : "";
            return (
              <Button
                key={address}
                href={address}
                variant="contained"
                aria-label={`Download ${file || `${platform} ${build.version_number}`}`}
                sx={{ textTransform: "none", overflowWrap: "anywhere" }}
              >
                Download {file}
              </Button>
            );
          })}
          {releasePage && releasePage !== files[0] && (
            <Button
              href={releasePage}
              target="_blank"
              rel="noopener"
              aria-label={`Release page of ${platform} ${build.version_number} (opens in a new tab)`}
            >
              Release page ↗
            </Button>
          )}
        </Stack>
        {(build.release_notes || files.length > 0) && (
          <Box component="details">
            <Box component="summary" sx={{ cursor: "pointer" }}>
              Details
            </Box>
            {build.release_notes && (
              <Typography sx={{ mt: 1, whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>
                {build.release_notes}
              </Typography>
            )}
            {files.length > 0 && (
              <Typography variant="body2" color="textSecondary" sx={{ mt: 1, overflowWrap: "anywhere" }}>
                SHA-256: {build.checksum}
              </Typography>
            )}
          </Box>
        )}
      </Stack>
    </Paper>
  );
}

/** Only addresses that a link may open. Anything else could run a script when it is pressed. */
function webAddresses(values: unknown): string[] {
  if (!Array.isArray(values)) return [];
  const addresses = values.filter((value) => typeof value === "string" && /^https?:\/\//i.test(value) && URL.canParse(value));
  return [...new Set(addresses as string[])];
}

/** The last part of the address. Decoding can fail, and then the address's own spelling will do. */
function fileName(address: string): string {
  const { pathname, hostname } = new URL(address);
  const last = pathname.split("/").filter(Boolean).pop() ?? hostname;
  try {
    return decodeURIComponent(last);
  } catch {
    return last;
  }
}
