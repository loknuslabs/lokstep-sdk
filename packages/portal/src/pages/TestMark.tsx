import { Chip } from "@mui/material";

/** Marks what an administrator's own test of the portal made up. */
export function TestMark({ of }: { of: { is_test: boolean } }) {
  return of.is_test ? <Chip label="Test" size="small" variant="outlined" /> : null;
}
