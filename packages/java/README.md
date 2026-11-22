# lokstep

Official LokSTEP SDK for Java 17+. The artifact does not depend on Spring or Quarkus. Quarkus and other JVM applications can depend on it directly.

```xml
<repositories>
  <repository>
    <id>github</id>
    <url>https://maven.pkg.github.com/loknuslabs/lokstep-sdk</url>
  </repository>
</repositories>

<dependency>
  <groupId>io.loknus</groupId>
  <artifactId>lokstep</artifactId>
  <version>0.1.0</version>
</dependency>
```

The repository id must match a server in Maven settings. Use your GitHub username and a personal access token with `read:packages` as the password.

## Start

```java
try (LokSTEP lokstep = new LokSTEP(LokSTEPConfig.builder("your-application-id")
        .baseUrl("https://api.lokstep.com")
        .apiKey("your-api-key")
        .timeoutMillis(10000)
        .build())) {
    var testimonials = lokstep.publicApi().testimonials().list(null);
}
```

`public` is a Java keyword, so the public namespace is `publicApi()`. Timeouts are milliseconds. `retries(0)` disables retries. Only `GET` and `HEAD` are retried. `cache(true)` stores `GET` responses that include `Cache-Control: max-age`.

Public calls do not send credentials. `apiKey` is sent as `Authorization: Api-Key ...` and is preferred over `accessToken`. Authenticated modules are `licensing()`, `builds()`, `payments()`, `beta()`, `feedback()`, and `analytics()`. `raw()` is the generated `ApiClient`. Pass `httpClient` to start from your own `OkHttpClient`; the SDK still adds its interceptor.

`pricing`, `features`, `changelog`, `announcements`, and `downloads` throw `LokSTEPException` with code `unsupported`.

## Errors

`LokSTEPException` exposes `getStatus()`, `getCode()`, `getRequestId()`, `isRetryable()`, and `getMessage()`. Response stack traces are not copied into the message.

## Build

From `packages/java`, with JDK 17+ and `JAVA_HOME` set:

```bash
./mvnw -B test
./mvnw -B -pl lokstep spotless:check
```
