#!/usr/bin/env bash
# Download Maven through the wrapper, with retries. Run it in CI before the first ./mvnw.
#
# The wrapper jar isn't in the repository, so mvnw downloads it: once, without a retry, and hiding the
# error. When Maven Central refused a request, the job failed with "Could not find or load main class
# org.apache.maven.wrapper.MavenWrapperMain".
set -euo pipefail

cd "$(dirname "$0")/../packages/java"
read -r -a delays <<<"${FETCH_MAVEN_DELAYS:-5 15 30 60}"

if bash ./mvnw --version; then
  exit 0
fi
for delay in "${delays[@]}"; do
  echo "::warning::Maven could not be downloaded. Trying again in ${delay} seconds."
  sleep "$delay"
  # Verbose, so that the log shows what the server answered.
  if MVNW_VERBOSE=true bash ./mvnw --version; then
    exit 0
  fi
done
echo "::error::Maven could not be downloaded from Maven Central. The log above has the reason."
exit 1
