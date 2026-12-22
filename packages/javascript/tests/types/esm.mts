// An ES module TypeScript project. Compiled by `yarn check:types` against the built package, never run.
import { LokSTEP, type VersionCheckResult } from "@loknuslabs/lokstep-sdk";

export const check = (): Promise<VersionCheckResult> => new LokSTEP({ applicationId: "x" }).versions.check("y");
