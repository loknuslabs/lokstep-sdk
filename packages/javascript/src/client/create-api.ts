import createClient from "openapi-fetch";

import type { ResolvedConfig } from "../core/config";
import { createSdkFetch } from "../core/fetch";
import type { paths } from "../generated/schema";

export function createApiClient(config: ResolvedConfig) {
  return createClient<paths>({
    baseUrl: config.baseUrl,
    fetch: createSdkFetch(config),
  });
}

export type ApiClient = ReturnType<typeof createApiClient>;
