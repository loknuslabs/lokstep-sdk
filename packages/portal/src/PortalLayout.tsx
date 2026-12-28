import { useId, useState, type ReactNode } from "react";
import type { PortalCustomer } from "@loknuslabs/lokstep-sdk";
import { Box, Button, List, ListItem, ListItemButton, ListItemText, Menu, MenuItem, Stack, Typography } from "@mui/material";
import { NavLink, useLocation } from "react-router";

import type { Account } from "./account";
import type { ExtraPage } from "./LokStepPortal";

interface PortalLayoutProps {
  account: Account;
  customer: PortalCustomer;
  extraPages: ExtraPage[];
  children: ReactNode;
}

/** The app's name and the customer's menu on top, the pages beside the content. On a phone the pages are a row. */
export function PortalLayout({ account, customer, extraPages, children }: PortalLayoutProps) {
  // NavLink compares whole addresses, and "/account/" is the same page as "/account".
  const isHome = useLocation().pathname.replace(/\/+$/, "") === account.base;
  const links = [{ to: account.home, label: "Account" }].concat(
    extraPages.map(({ path, label }) => ({ to: `${account.base}/${path.replace(/\/\*$/, "")}`, label })),
  );
  return (
    <Box>
      <Stack
        direction="row"
        spacing={2}
        sx={{ alignItems: "center", justifyContent: "space-between", borderBottom: 1, borderColor: "divider", pb: 1 }}
      >
        <Typography component="p" variant="h6" noWrap>
          {customer.app.name}
        </Typography>
        <CustomerMenu account={account} customer={customer} />
      </Stack>
      <Box sx={{ display: { md: "flex" }, gap: 4, pt: 2 }}>
        <Box component="nav" aria-label="Account" sx={{ flex: "none", width: { md: 200 } }}>
          <List disablePadding sx={{ display: { xs: "flex", md: "block" }, overflowX: "auto" }}>
            {links.map(({ to, label }) => (
              <ListItem key={to} disablePadding sx={{ width: { xs: "auto", md: "100%" } }}>
                <ListItemButton
                  component={NavLink}
                  to={to}
                  end={to === account.home && !isHome}
                  sx={{ borderRadius: 1, whiteSpace: "nowrap", "&[aria-current=page]": { bgcolor: "action.selected" } }}
                >
                  <ListItemText primary={label} />
                </ListItemButton>
              </ListItem>
            ))}
            <ListItem disablePadding sx={{ width: { xs: "auto", md: "100%" } }}>
              <ListItemButton
                component="a"
                href={account.securityUrl}
                target="_blank"
                rel="noopener"
                aria-label="Security (opens in a new tab)"
                sx={{ borderRadius: 1, whiteSpace: "nowrap" }}
              >
                <ListItemText primary="Security ↗" />
              </ListItemButton>
            </ListItem>
          </List>
        </Box>
        <Box sx={{ flex: 1, minWidth: 0, pt: { xs: 2, md: 0 } }}>{children}</Box>
      </Box>
    </Box>
  );
}

function CustomerMenu({ account, customer }: { account: Account; customer: PortalCustomer }) {
  const [anchor, setAnchor] = useState<HTMLElement | null>(null);
  const menuId = useId();
  return (
    <>
      <Button
        color="inherit"
        aria-haspopup="menu"
        aria-expanded={anchor !== null}
        aria-controls={anchor ? menuId : undefined}
        onClick={(event) => setAnchor(event.currentTarget)}
        endIcon={<span aria-hidden>▾</span>}
        sx={{ minWidth: 0, textTransform: "none" }}
      >
        <Box component="span" sx={{ overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
          {customer.first_name || customer.email}
        </Box>
      </Button>
      <Menu id={menuId} anchorEl={anchor} open={anchor !== null} onClose={() => setAnchor(null)}>
        <MenuItem onClick={() => void account.signOut()}>Sign out</MenuItem>
      </Menu>
    </>
  );
}
