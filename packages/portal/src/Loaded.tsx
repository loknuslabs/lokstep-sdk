import type { ReactNode } from "react";
import { Alert, Box, Button, CircularProgress, Pagination, Stack } from "@mui/material";

import type { Loadable } from "./useRequest";
import { View } from "./View";

interface LoadedProps<T> {
  request: Loadable<T>;
  /** What is loading, for example "your licenses". */
  what: string;
  children: (data: T) => ReactNode;
}

/** Shows something once it is loaded. Until then it says so, and it offers another try when it fails. */
export function Loaded<T>({ request: { data, failed, retried, retry }, what, children }: LoadedProps<T>) {
  const failure = failed && (
    <Alert
      severity="error"
      action={
        <Button color="inherit" size="small" onClick={retry}>
          Try again
        </Button>
      }
    >
      We couldn&apos;t load {what}. Try again in a moment.
    </Alert>
  );
  if (data !== undefined) {
    return (
      <View key="loaded" replaced={retried}>
        {failure}
        {children(data)}
      </View>
    );
  }
  if (failure) {
    return (
      <View key="failed" replaced={retried}>
        {failure}
      </View>
    );
  }
  return (
    <View key="loading" role="status" replaced={retried}>
      <Loading>Loading {what}…</Loading>
    </View>
  );
}

export function Loading({ children }: { children: ReactNode }) {
  return (
    <Stack direction="row" spacing={2} sx={{ alignItems: "center", py: 2 }}>
      <CircularProgress size={24} aria-hidden />
      <span>{children}</span>
    </Stack>
  );
}

/** How many entries a page of a list has. */
export const PAGE_SIZE = 20;

interface PagesProps {
  count: number;
  page: number;
  onChange: (page: number) => void;
}

export function Pages({ count, page, onChange }: PagesProps) {
  const pages = Math.ceil(count / PAGE_SIZE);
  if (pages < 2) return null;
  return (
    <Box sx={{ mt: 2 }}>
      <Pagination count={pages} page={page} onChange={(_event, next) => onChange(next)} />
    </Box>
  );
}
