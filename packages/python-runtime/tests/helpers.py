"""Builders for signed LokSTEP documents, made the way ``lokstep-services`` makes them.

The backend (``enforcement/services/key_service.py``, ``enforcement/services/manifest_builder.py``)
signs with a platform root key that certifies a per-app Ed25519 key. These helpers reproduce that
chain with throwaway keys so tests can pass the root to ``Keyring(...)`` directly:

- keys travel as standard base64 (with padding) of their raw 32 bytes;
- the root signs ``canonicalize(certificate)``, the app key signs the payload bytes;
- timestamps are ``YYYY-MM-DDTHH:MM:SSZ``;
- manifests on disk are exactly ``canonicalize(document)`` with no trailing newline.

Later tasks (integrity, licensing, startup) reuse these builders.
"""

from __future__ import annotations

import base64
import hashlib
import json
import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.manifest.keyring import Keyring, RootEntry

DEFAULT_APP_ID = "8b9e0f0a-1c2d-4e5f-8a9b-0c1d2e3f4a5b"
DEFAULT_BUILD_ID = "3f1c2b4a-5d6e-4f70-8a91-b2c3d4e5f607"
DEFAULT_BASE_URL = "https://lokstep-api.test"
DEFAULT_ISSUED_AT = datetime(2026, 12, 21, 10, 0, 0, tzinfo=UTC)


def b64(raw: bytes) -> str:
    return base64.b64encode(raw).decode("ascii")


def timestamp(value: datetime) -> str:
    return value.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def public_b64(private_key: Ed25519PrivateKey) -> str:
    raw = private_key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    return b64(raw)


@dataclass
class Root:
    """A throwaway platform root, standing in for ``RootSigner``."""

    kid: str = "root-test-1"
    environment: str = "test"
    api_origins: tuple[str, ...] = (DEFAULT_BASE_URL,)
    private_key: Ed25519PrivateKey = field(default_factory=Ed25519PrivateKey.generate)

    @property
    def entry(self) -> RootEntry:
        return RootEntry(
            kid=self.kid,
            public_key_b64=public_b64(self.private_key),
            environment=self.environment,
            api_origins=self.api_origins,
        )

    def keyring(self, *others: Root) -> Keyring:
        return Keyring(roots={root.kid: root.entry for root in (self, *others)})

    def keyring_json(self) -> dict:
        return {
            "roots": [
                {
                    "kid": self.kid,
                    "public_key": public_b64(self.private_key),
                    "environment": self.environment,
                    "api_origins": list(self.api_origins),
                }
            ]
        }

    def sign(self, data: bytes) -> str:
        return b64(self.private_key.sign(data))

    def certify(
        self,
        *,
        app_id: str = DEFAULT_APP_ID,
        not_before: datetime = DEFAULT_ISSUED_AT - timedelta(days=1),
        not_after: datetime = DEFAULT_ISSUED_AT + timedelta(days=364),
        kid: str | None = None,
        private_key: Ed25519PrivateKey | None = None,
        extra: dict | None = None,
    ) -> AppKey:
        """An app key and its root-signed certificate, as ``key_service._create_key`` makes."""
        private_key = private_key or Ed25519PrivateKey.generate()
        public = public_b64(private_key)
        kid = kid or "app-" + hashlib.sha256(base64.b64decode(public)).hexdigest()[:20]
        certificate = {
            "schema_version": 1,
            "alg": "Ed25519",
            "kid": kid,
            "app_id": app_id,
            "public_key": public,
            "not_before": timestamp(not_before),
            "not_after": timestamp(not_after),
            "root_kid": self.kid,
            **(extra or {}),
        }
        return AppKey(
            kid=kid,
            private_key=private_key,
            certificate=certificate,
            certificate_signature=self.sign(canonicalize(certificate)),
        )


@dataclass
class AppKey:
    kid: str
    private_key: Ed25519PrivateKey
    certificate: dict
    certificate_signature: str

    def envelope(self, payload_bytes: bytes) -> dict:
        """The envelope of ``build_signature_envelope``."""
        return {
            "schema_version": 1,
            "kid": self.kid,
            "alg": "Ed25519",
            "signature": b64(self.private_key.sign(payload_bytes)),
            "certificate": dict(self.certificate),
            "certificate_signature": self.certificate_signature,
        }


def runtime_manifest(
    *,
    app_id: str = DEFAULT_APP_ID,
    build_id: str = DEFAULT_BUILD_ID,
    base_url: str = DEFAULT_BASE_URL,
    issued_at: datetime = DEFAULT_ISSUED_AT,
    channel: str = "beta",
    licensing_required: bool = True,
    grace_hours: int = 72,
    integrity_required: bool = True,
    updates_enabled: bool = True,
    check_on_startup: bool = True,
) -> dict:
    """A runtime manifest with the exact keys of ``manifest_builder.build_runtime_manifest``."""
    return {
        "schema_version": 1,
        "issued_at": timestamp(issued_at),
        "build": {
            "id": build_id,
            "app_id": app_id,
            "app_slug": "pennypusher",
            "version": "1.2.0-beta.3",
            "channel": channel,
            "distribution": "docker",
            "platform": "linux",
            "architecture": "amd64",
            "component": "server",
            "source": {"repository": "loknuslabs/pennypusher", "sha": "a" * 40, "auth": "oidc"},
        },
        "policy": {
            "node_revisions": [[str(uuid.UUID(int=1)), 4], [str(uuid.UUID(int=2)), 2]],
            "licensing": {"required": licensing_required, "grace_hours": grace_hours},
            "integrity": {
                "required": integrity_required,
                "algorithm": "sha256",
                "manifest": "checksums.json",
            },
            "updates": {"enabled": updates_enabled, "check_on_startup": check_on_startup},
        },
        "api": {
            "base_url": base_url,
            "license_validation_path": "/api/v1/runtime/license/validate/",
            "version_check_path": "/api/v1/runtime/versions/check/",
        },
    }


def checksum_manifest(
    *,
    build_id: str = DEFAULT_BUILD_ID,
    files: dict[str, str] | None = None,
    include: list[str] | None = None,
    exclude: list[str] | None = None,
) -> dict:
    """A ``checksums.json`` (schema 2) with the exact keys ``lokstep-runtime finalize`` writes."""
    return {
        "schema_version": 2,
        "build_id": build_id,
        "algorithm": "sha256",
        "root": "/app",
        "include": list(include if include is not None else ["**/*"]),
        "exclude": list(exclude if exclude is not None else ["media/**"]),
        "files": dict(
            files
            if files is not None
            else {"app/main.py": hashlib.sha256(b"print('hi')\n").hexdigest()}
        ),
    }


@dataclass
class WrittenManifests:
    directory: Path
    runtime: dict
    runtime_bytes: bytes
    checksums: dict | None
    checksums_bytes: bytes | None
    app_key: AppKey


def digest_statement(build_id: str, checksums_bytes: bytes, runtime_bytes: bytes) -> dict:
    """The statement LokSTEP signs at finalize (services' ``build_checksum_digest_statement``)."""
    return {
        "schema_version": 2,
        "type": "checksum_manifest_digest",
        "build_id": build_id,
        "algorithm": "sha256",
        "checksum_manifest_sha256": hashlib.sha256(checksums_bytes).hexdigest(),
        "runtime_manifest_sha256": hashlib.sha256(runtime_bytes).hexdigest(),
    }


def checksum_signature(
    app_key: AppKey, build_id: str, checksums_bytes: bytes, runtime_bytes: bytes
) -> dict:
    """The ``checksums.json.sig`` envelope LokSTEP returns for these bytes."""
    statement = digest_statement(build_id, checksums_bytes, runtime_bytes)
    return app_key.envelope(canonicalize(statement))


def write_manifests(
    directory: Path,
    *,
    root: Root,
    app_key: AppKey | None = None,
    runtime: dict | None = None,
    checksums: dict | None = None,
    runtime_bytes: bytes | None = None,
    write_checksums: bool = True,
) -> WrittenManifests:
    """
    Write ``runtime-manifest.json`` (+ ``.sig``) and, by default, ``checksums.json`` (+ ``.sig``)
    the way CI does: canonical bytes, envelopes from the same app key. The checksum envelope signs
    the digest statement for ``checksums.json``'s own ``build_id`` (or the runtime's build ID when
    the document has none).
    """
    directory.mkdir(parents=True, exist_ok=True)
    runtime = runtime if runtime is not None else runtime_manifest()
    build = runtime.get("build") if isinstance(runtime.get("build"), dict) else {}
    app_key = app_key or root.certify(app_id=build.get("app_id") or DEFAULT_APP_ID)
    runtime_bytes = runtime_bytes if runtime_bytes is not None else canonicalize(runtime)
    (directory / "runtime-manifest.json").write_bytes(runtime_bytes)
    (directory / "runtime-manifest.json.sig").write_text(
        json.dumps(app_key.envelope(runtime_bytes)), encoding="utf-8"
    )
    checksums_bytes = None
    if write_checksums:
        if checksums is None:
            checksums = checksum_manifest(build_id=build.get("id") or DEFAULT_BUILD_ID)
        checksums_bytes = canonicalize(checksums)
        statement_build_id = checksums.get("build_id")
        if not isinstance(statement_build_id, str):
            statement_build_id = build.get("id") or DEFAULT_BUILD_ID
        (directory / "checksums.json").write_bytes(checksums_bytes)
        signature = checksum_signature(app_key, statement_build_id, checksums_bytes, runtime_bytes)
        (directory / "checksums.json.sig").write_text(json.dumps(signature), encoding="utf-8")
    return WrittenManifests(directory, runtime, runtime_bytes, checksums, checksums_bytes, app_key)
