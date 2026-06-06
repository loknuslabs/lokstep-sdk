# LokSTEP SDK Requirements

## Overview

The LokSTEP SDKs provide a common startup validation and licensing framework across multiple programming languages and frameworks.

The goal is to allow application developers to integrate LokSTEP licensing, machine validation, checksum verification, and build validation with minimal implementation effort.

All SDKs must expose a consistent API and validation behavior regardless of language.

---

## Supported SDKs

### Java SDK

Repository:

```text
lokstep-sdks/java
```

Target Platforms:

- Java 17+
- Maven
- Quarkus
- Spring Boot (future compatibility)

---

### Python SDK

Repository:

```text
lokstep-sdks/python
```

Target Platforms:

- Python 3.11+
- Django
- FastAPI (future compatibility)
- Standalone Python applications

---

### TypeScript SDK

Repository:

```text
lokstep-sdks/typescript
```

Target Platforms:

- React
- React Native

The React and React Native implementations should share as much code as possible.

Platform-specific functionality should be abstracted behind adapters.

---

# Common SDK Requirements

All SDKs must provide the same capabilities.

---

# Configuration

Configuration must be provided through environment variables.

Required variables:

```text
LOKSTEP_BASE_URL
LOKSTEP_LICENSE_KEY
LOKSTEP_APPLICATION_ID
```

Optional:

```text
LOKSTEP_ENVIRONMENT
LOKSTEP_DEBUG
LOKSTEP_TIMEOUT_SECONDS
```

---

# Startup Validation

Each SDK must expose a startup validation sequence.

Example:

```java
LokStep.validateStartup();
```

```python
LokStep.validate_startup()
```

```typescript
await LokStep.validateStartup()
```

The validation sequence must execute in the following order.

---

## Step 1 - Internet Connectivity Validation

Determine whether the client can reach the configured LokSTEP server.

Requirements:

- Verify DNS resolution
- Verify HTTPS connectivity
- Respect configurable timeout
- Provide meaningful error messages
- Support retry policies

Failure Conditions:

- DNS failure
- Connection timeout
- SSL validation failure

---

## Step 2 - License Key Format Validation

Validate that the configured license key is a valid UUID.

Requirements:

- Validate before making API requests
- Support UUID v4 format
- Fail fast on invalid values

Failure Conditions:

- Missing license key
- Invalid UUID format

---

## Step 3 - Machine Identifier Generation

Generate a stable machine identifier.

Requirements:

- Identifier must remain stable across application restarts
- Identifier should survive software upgrades
- Identifier should not depend on process state
- Identifier should be deterministic

Generated identifier should be hashed before transmission to LokSTEP.

Recommended hashing:

```text
SHA-256
```

---

## Step 4 - Checksum Generation

Generate a checksum representing the application being executed.

Purpose:

- Tamper detection
- Build validation
- License enforcement

Requirements:

- Produce deterministic output
- Exclude temporary files
- Exclude runtime-generated files
- Exclude cache directories
- Exclude log files

Recommended Algorithm:

```text
SHA-256
```

---

## Step 5 - Build Validation API

Call LokSTEP API.

Request should include:

```json
{
  "license_key": "",
  "machine_id": "",
  "checksum": "",
  "application_id": "",
  "sdk_version": "",
  "platform": ""
}
```

Expected Response:

```json
{
  "valid": true,
  "license_status": "active",
  "build_status": "approved",
  "expires_at": null
}
```

Failure Conditions:

- Invalid license
- Revoked license
- Build mismatch
- Machine limit exceeded
- Expired license

---

# Machine Identifier Requirements

Machine identifiers must be generated differently per operating system.

The implementation details should be hidden behind a common interface.

---

## macOS

Generate machine identifier using:

Priority Order:

1. IOPlatformUUID
2. Hardware UUID
3. Fallback generated UUID

Examples:

```bash
ioreg -rd1 -c IOPlatformExpertDevice
```

Requirements:

- Stable across reboots
- Not dependent on network hardware

---

## Windows

Generate machine identifier using:

Priority Order:

1. Machine GUID
2. BIOS UUID
3. Fallback generated UUID

Registry Source:

```text
HKLM\SOFTWARE\Microsoft\Cryptography\MachineGuid
```

Requirements:

- Stable across reboots
- Not dependent on network adapters

---

## Linux

Generate machine identifier using:

Priority Order:

1. /etc/machine-id
2. D-Bus machine ID
3. Fallback generated UUID

Requirements:

- Stable across reboots
- Stable across application upgrades

---

# Local Machine Cache

SDKs should maintain a local cache.

Purpose:

- Avoid unnecessary API requests
- Support temporary offline execution

Storage Options:

Java:

```text
~/.lokstep/
```

Python:

```text
~/.lokstep/
```

TypeScript Desktop:

```text
User application data directory
```

Contents:

```json
{
  "machine_id": "",
  "last_validation": "",
  "license_status": ""
}
```

---

# Offline Grace Period

SDKs should support optional offline execution.

Requirements:

- Configurable grace period
- Last successful validation timestamp
- Automatic revalidation when connectivity returns

Example:

```text
7 days
```

---

# Logging

Provide configurable logging.

Levels:

```text
DEBUG
INFO
WARN
ERROR
```

Requirements:

- Sensitive information must never be logged
- License keys must be redacted
- Machine identifiers must be redacted

---

# Error Handling

Provide structured exceptions.

Examples:

```text
InvalidLicenseException
BuildValidationException
MachineLimitExceededException
ChecksumValidationException
ConnectivityException
```

---

# Java SDK Requirements

Package:

```text
com.loknus.lokstep
```

Build Tool:

```text
Maven
```

Requirements:

- Quarkus compatible
- JVM applications
- Native image compatibility where possible
- Dependency injection support

Public API:

```java
LokStep.validateStartup();
LokStep.generateMachineId();
LokStep.generateChecksum();
```

---

# Python SDK Requirements

Package:

```text
lokstep
```

Requirements:

- Django integration helpers
- Middleware support
- Management command support
- Standalone execution support

Public API:

```python
validate_startup()
generate_machine_id()
generate_checksum()
```

Optional Django integration:

```python
INSTALLED_APPS = [
    "lokstep"
]
```

---

# TypeScript SDK Requirements

Package:

```text
@lokstep/sdk
```

Supported Frameworks:

- React
- React Native

Requirements:

- Browser support
- Mobile support
- Shared codebase where possible
- Tree-shakeable builds

Public API:

```typescript
await validateStartup()
generateMachineId()
generateChecksum()
```

---

# React Requirements

Provide:

- Startup hooks
- Context provider
- License status hook

Examples:

```typescript
useLokStep()
```

```typescript
useLicenseStatus()
```

---

# React Native Requirements

Provide:

- Native machine ID generation
- Native secure storage support
- Startup hooks
- License status hooks

Requirements:

- iOS support
- Android support

---

# SDK Versioning

All SDKs must expose:

```text
SDK Version
Platform
Operating System
Runtime Version
```

These values must be included in validation requests.

---

# Future Enhancements

Planned capabilities:

- Feature flag support
- Build channel enforcement
- Dev/Beta/Staging/Production validation
- Telemetry reporting
- Automatic build registration
- License usage analytics
- Secure update validation
- Public/private key signature validation