/** A small site with a look of its own that mounts the portal. It is for trying the package, not for production. */
import { StrictMode } from "react";
import { AppBar, Button, Container, createTheme, CssBaseline, ThemeProvider, Toolbar, Typography } from "@mui/material";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Link, Route, Routes } from "react-router";

import { LokStepPortal, useLokStepAccount } from "../src/index";

const portal = {
  applicationId: import.meta.env.VITE_APPLICATION_ID,
  clientId: import.meta.env.VITE_CLIENT_ID,
  basePath: "/account",
  apiUrl: import.meta.env.VITE_API_URL,
  signInPage: import.meta.env.VITE_SIGN_IN_PAGE,
};

const theme = createTheme({
  palette: { mode: "dark", primary: { main: "#ffb74d" }, background: { default: "#14211d", paper: "#1c2e28" } },
  typography: { fontFamily: "Georgia, serif" },
  shape: { borderRadius: 12 },
});

function Header() {
  const { isSignedIn } = useLokStepAccount(portal);
  return (
    <AppBar position="static" color="transparent" elevation={0}>
      <Toolbar>
        <Button component={Link} to="/" color="inherit">
          Example site
        </Button>
        <Button component={Link} to="/account" sx={{ ml: "auto" }}>
          {isSignedIn ? "Account" : "Sign in"}
        </Button>
      </Toolbar>
    </AppBar>
  );
}

const servers = {
  path: "servers",
  label: "My servers",
  element: (
    <Typography component="h1" variant="h4">
      My servers
    </Typography>
  ),
};

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <BrowserRouter>
        <Header />
        <Container component="main" sx={{ py: 3 }}>
          <Routes>
            <Route index element={<Typography variant="h3">Welcome</Typography>} />
            <Route path="/account/*" element={<LokStepPortal {...portal} extraPages={[servers]} />} />
          </Routes>
        </Container>
      </BrowserRouter>
    </ThemeProvider>
  </StrictMode>,
);
