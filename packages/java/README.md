# lokstep-sdk-java

Official LokSTEP SDK for Java 17+. The artifact does not depend on Spring or Quarkus. Quarkus and other JVM applications can depend on it directly.

```xml
<repositories>
  <repository>
    <id>github</id>
    <url>https://maven.pkg.github.com/loknuslabs/lokstep-sdk</url>
  </repository>
</repositories>

<dependency>
  <groupId>io.loknuslabs</groupId>
  <artifactId>lokstep-sdk-java</artifactId>
  <version>1.5.0</version>
</dependency>
```

The repository id must match a server in Maven settings. Use your GitHub username and a personal access token with `read:packages` as the password.

## Start

```java
try (LokSTEP lokstep = new LokSTEP(LokSTEPConfig.builder("your-application-id")
        .baseUrl("https://api.lokstep.net")
        .apiKey("your-api-key")
        .timeoutMillis(10000)
        .build())) {
    var testimonials = lokstep.publicApi().testimonials().list(null);
}
```

`public` is a Java keyword, so the public namespace is `publicApi()`. Timeouts are milliseconds. `retries(0)` disables retries. Only `GET` and `HEAD` are retried. `cache(true)` stores `GET` responses that include `Cache-Control: max-age`.

Per-application registration: the application administrator sets registration to `private` (closed), `beta` (invitation required) or `public` (open) in LokSTEP, so your app never needs a code change to open up. Call `registration().status(null)` first to hide or replace your signup form, then `registration().register(new RegisterUserRequest().email(...).password(...).invitationToken(...))`. Registration is always sent without credentials and scoped to the configured application id. A private application throws `RegistrationClosedException` (`getRegistrationMode()`, code `registration_closed`). Free trials are separate: they depend only on the app's license rules. A beta application only registers callers who pass the invitation token from their invitation email; every other beta caller gets the same acknowledgement as a success, so rely on `status` to tell users the beta is invite-only. The mode only protects registration flows that declare the application, so keep checking access (license or beta membership) in your own app for hard enforcement.

Public calls do not send credentials. `apiKey` is sent as `Authorization: Api-Key ...` and is preferred over `accessToken`. Authenticated modules are `licensing()`, `builds()`, `payments()`, `beta()`, `feedback()`, `analytics()`, `audit()`, and `appMembers()`. `registration()` is anonymous. `raw()` is the generated `ApiClient`. Pass `httpClient` to start from your own `OkHttpClient`; the SDK still adds its interceptor.

Application admins read `audit().forApp(null, null)`; organization owners and admins read `audit().forOrganization(...)`; staff read `audit().platform(...)`. `appMembers().grant(...)` sends an invitation, and the person gets the role when they accept. It always returns the same acknowledgement, whether or not the address has an account. `appMembers().entitlements(null, null)` returns the signed-in user's effective application roles and capabilities.

`pricing`, `features`, and `announcements` throw `LokSTEPException` with code `unsupported`. `publicApi().downloads()` returns the newest stable build per component and platform and `publicApi().changelog()` the whole stable release history with release notes.

Licensing without a payment (org owners and admins): `licensing().issue(request)` and `licensing().issueBulk(request)`. A signed-in user can `licensing().startTrial(null)` when the app offers a free trial and `licensing().claim(key)` for a key issued to their email. Owners manage trial settings with `getRules` and `updateRules`. `builds().updateReleaseNotes(...)` rewrites the notes of every platform build of a version.

## Errors

`LokSTEPException` exposes `getStatus()`, `getCode()`, `getRequestId()`, `isRetryable()`, and `getMessage()`. Response stack traces are not copied into the message.

## Build

From `packages/java`, with JDK 17+ and `JAVA_HOME` set:

```bash
./mvnw -B test
./mvnw -B -pl lokstep spotless:check
```
