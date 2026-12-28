import { useEffect, useRef, type ReactNode } from "react";
import { Box } from "@mui/material";

interface ViewProps {
  /** True when this view replaced the button the person just pressed. */
  replaced: boolean;
  role?: "status";
  children: ReactNode;
}

/** A view that takes the keyboard focus over when the focused button disappeared with the view before it. */
export function View({ replaced, role, children }: ViewProps) {
  const view = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (replaced && document.activeElement === document.body) view.current?.focus();
  }, [replaced]);
  return (
    <Box ref={view} tabIndex={-1} role={role} sx={{ outline: "none" }}>
      {children}
    </Box>
  );
}
