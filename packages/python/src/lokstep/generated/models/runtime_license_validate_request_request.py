from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuntimeLicenseValidateRequestRequest")


@_attrs_define
class RuntimeLicenseValidateRequestRequest:
    """
    Attributes:
        license_key (str):
        installation_id (str):
        nonce (str):
        dev_mode (bool):
        build_id (None | Unset | UUID):
        runtime_manifest_sha256 (None | str | Unset):
    """

    license_key: str
    installation_id: str
    nonce: str
    dev_mode: bool
    build_id: None | Unset | UUID = UNSET
    runtime_manifest_sha256: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        license_key = self.license_key

        installation_id = self.installation_id

        nonce = self.nonce

        dev_mode = self.dev_mode

        build_id: None | str | Unset
        if isinstance(self.build_id, Unset):
            build_id = UNSET
        elif isinstance(self.build_id, UUID):
            build_id = str(self.build_id)
        else:
            build_id = self.build_id

        runtime_manifest_sha256: None | str | Unset
        if isinstance(self.runtime_manifest_sha256, Unset):
            runtime_manifest_sha256 = UNSET
        else:
            runtime_manifest_sha256 = self.runtime_manifest_sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "license_key": license_key,
                "installation_id": installation_id,
                "nonce": nonce,
                "dev_mode": dev_mode,
            }
        )
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if runtime_manifest_sha256 is not UNSET:
            field_dict["runtime_manifest_sha256"] = runtime_manifest_sha256

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("license_key", (None, str(self.license_key).encode(), "text/plain")))

        files.append(("installation_id", (None, str(self.installation_id).encode(), "text/plain")))

        files.append(("nonce", (None, str(self.nonce).encode(), "text/plain")))

        files.append(("dev_mode", (None, str(self.dev_mode).encode(), "text/plain")))

        if not isinstance(self.build_id, Unset):
            if isinstance(self.build_id, UUID):
                files.append(("build_id", (None, str(self.build_id), "text/plain")))
            else:
                files.append(("build_id", (None, str(self.build_id).encode(), "text/plain")))

        if not isinstance(self.runtime_manifest_sha256, Unset):
            if isinstance(self.runtime_manifest_sha256, str):
                files.append(
                    (
                        "runtime_manifest_sha256",
                        (None, str(self.runtime_manifest_sha256).encode(), "text/plain"),
                    )
                )
            else:
                files.append(
                    (
                        "runtime_manifest_sha256",
                        (None, str(self.runtime_manifest_sha256).encode(), "text/plain"),
                    )
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        license_key = d.pop("license_key")

        installation_id = d.pop("installation_id")

        nonce = d.pop("nonce")

        dev_mode = d.pop("dev_mode")

        def _parse_build_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_id_type_0 = UUID(data)

                return build_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        build_id = _parse_build_id(d.pop("build_id", UNSET))

        def _parse_runtime_manifest_sha256(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        runtime_manifest_sha256 = _parse_runtime_manifest_sha256(
            d.pop("runtime_manifest_sha256", UNSET)
        )

        runtime_license_validate_request_request = cls(
            license_key=license_key,
            installation_id=installation_id,
            nonce=nonce,
            dev_mode=dev_mode,
            build_id=build_id,
            runtime_manifest_sha256=runtime_manifest_sha256,
        )

        runtime_license_validate_request_request.additional_properties = d
        return runtime_license_validate_request_request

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
