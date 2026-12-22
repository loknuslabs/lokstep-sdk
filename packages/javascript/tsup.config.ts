import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
  format: ["esm", "cjs"],
  dts: true,
  clean: true,
  sourcemap: true,
  target: "es2022",
  // Bundled: left external, the CommonJS build imports it as an ES module with no usable default export,
  // and `new LokSTEP()` throws "import_openapi_fetch.default is not a function".
  noExternal: ["openapi-fetch"],
});
