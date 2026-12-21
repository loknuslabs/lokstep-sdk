from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BuildEnforcementSnapshot")


@_attrs_define
class BuildEnforcementSnapshot:
    """What LokSTEP applied to a build and signed. Carries the public key id only, never key material.

    Attributes:
        build_id (UUID):
        schema_version (int):
        resolved_settings (Any):
        ci_settings (Any):
        contributing_nodes (Any):
        runtime_manifest (str):
        runtime_manifest_sha256 (str):
        checksum_manifest_sha256 (str):
        kid (str):
        created_at (datetime.datetime):
        finalized_at (datetime.datetime | None):
    """

    build_id: UUID
    schema_version: int
    resolved_settings: Any
    ci_settings: Any
    contributing_nodes: Any
    runtime_manifest: str
    runtime_manifest_sha256: str
    checksum_manifest_sha256: str
    kid: str
    created_at: datetime.datetime
    finalized_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = str(self.build_id)

        schema_version = self.schema_version

        resolved_settings = self.resolved_settings

        ci_settings = self.ci_settings

        contributing_nodes = self.contributing_nodes

        runtime_manifest = self.runtime_manifest

        runtime_manifest_sha256 = self.runtime_manifest_sha256

        checksum_manifest_sha256 = self.checksum_manifest_sha256

        kid = self.kid

        created_at = self.created_at.isoformat()

        finalized_at: None | str
        if isinstance(self.finalized_at, datetime.datetime):
            finalized_at = self.finalized_at.isoformat()
        else:
            finalized_at = self.finalized_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "build_id": build_id,
                "schema_version": schema_version,
                "resolved_settings": resolved_settings,
                "ci_settings": ci_settings,
                "contributing_nodes": contributing_nodes,
                "runtime_manifest": runtime_manifest,
                "runtime_manifest_sha256": runtime_manifest_sha256,
                "checksum_manifest_sha256": checksum_manifest_sha256,
                "kid": kid,
                "created_at": created_at,
                "finalized_at": finalized_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_id = UUID(d.pop("build_id"))

        schema_version = d.pop("schema_version")

        resolved_settings = d.pop("resolved_settings")

        ci_settings = d.pop("ci_settings")

        contributing_nodes = d.pop("contributing_nodes")

        runtime_manifest = d.pop("runtime_manifest")

        runtime_manifest_sha256 = d.pop("runtime_manifest_sha256")

        checksum_manifest_sha256 = d.pop("checksum_manifest_sha256")

        kid = d.pop("kid")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_finalized_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finalized_at_type_0 = datetime.datetime.fromisoformat(data)

                return finalized_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finalized_at = _parse_finalized_at(d.pop("finalized_at"))

        build_enforcement_snapshot = cls(
            build_id=build_id,
            schema_version=schema_version,
            resolved_settings=resolved_settings,
            ci_settings=ci_settings,
            contributing_nodes=contributing_nodes,
            runtime_manifest=runtime_manifest,
            runtime_manifest_sha256=runtime_manifest_sha256,
            checksum_manifest_sha256=checksum_manifest_sha256,
            kid=kid,
            created_at=created_at,
            finalized_at=finalized_at,
        )

        build_enforcement_snapshot.additional_properties = d
        return build_enforcement_snapshot

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
