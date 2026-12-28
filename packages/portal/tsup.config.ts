import { defineConfig } from "tsup";

// ES modules only: React Router 8 has no CommonJS build. React, MUI, Emotion and the router are peer dependencies,
// which tsup leaves out, so a site never loads two copies.
export default defineConfig({
  entry: ["src/index.ts"],
  format: ["esm"],
  dts: true,
  clean: true,
  sourcemap: true,
  target: "es2022",
});
