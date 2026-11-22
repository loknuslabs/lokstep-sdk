from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="V1BuildsVersionUpgradeCheckCreateBody")


@_attrs_define
class V1BuildsVersionUpgradeCheckCreateBody:
    """
    Attributes:
        server_checksum (str):
        client_checksum (str):
        license_key (None | str | Unset):
    """

    server_checksum: str
    client_checksum: str
    license_key: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_checksum = self.server_checksum

        client_checksum = self.client_checksum

        license_key: None | str | Unset
        if isinstance(self.license_key, Unset):
            license_key = UNSET
        else:
            license_key = self.license_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "server_checksum": server_checksum,
                "client_checksum": client_checksum,
            }
        )
        if license_key is not UNSET:
            field_dict["license_key"] = license_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        server_checksum = d.pop("server_checksum")

        client_checksum = d.pop("client_checksum")

        def _parse_license_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        license_key = _parse_license_key(d.pop("license_key", UNSET))

        v1_builds_version_upgrade_check_create_body = cls(
            server_checksum=server_checksum,
            client_checksum=client_checksum,
            license_key=license_key,
        )

        v1_builds_version_upgrade_check_create_body.additional_properties = d
        return v1_builds_version_upgrade_check_create_body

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
