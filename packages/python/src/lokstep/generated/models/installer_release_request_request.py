from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types

T = TypeVar("T", bound="InstallerReleaseRequestRequest")


@_attrs_define
class InstallerReleaseRequestRequest:
    """
    Attributes:
        license_key (str):
        app (UUID):
        installation_id (str):
    """

    license_key: str
    app: UUID
    installation_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        license_key = self.license_key

        app = str(self.app)

        installation_id = self.installation_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "license_key": license_key,
                "app": app,
                "installation_id": installation_id,
            }
        )

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("license_key", (None, str(self.license_key).encode(), "text/plain")))

        files.append(("app", (None, str(self.app), "text/plain")))

        files.append(("installation_id", (None, str(self.installation_id).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        license_key = d.pop("license_key")

        app = UUID(d.pop("app"))

        installation_id = d.pop("installation_id")

        installer_release_request_request = cls(
            license_key=license_key,
            app=app,
            installation_id=installation_id,
        )

        installer_release_request_request.additional_properties = d
        return installer_release_request_request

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
