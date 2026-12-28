import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// The port is part of the address that is registered for the portal, so it must not move.
export default defineConfig({
  plugins: [react()],
  server: { port: 5180, strictPort: true },
  preview: { port: 5180, strictPort: true },
});
