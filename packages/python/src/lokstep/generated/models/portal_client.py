from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.registration_mode_enum import RegistrationModeEnum, check_registration_mode_enum

T = TypeVar("T", bound="PortalClient")


@_attrs_define
class PortalClient:
    """
    Attributes:
        app (UUID):
        name (str):
        logo_url (str):
        registration_mode (RegistrationModeEnum): * `private` - Private (registration closed)
            * `beta` - Beta (invitation required)
            * `public` - Public (open registration)
    """

    app: UUID
    name: str
    logo_url: str
    registration_mode: RegistrationModeEnum
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        name = self.name

        logo_url = self.logo_url

        registration_mode: str = self.registration_mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
                "name": name,
                "logo_url": logo_url,
                "registration_mode": registration_mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        name = d.pop("name")

        logo_url = d.pop("logo_url")

        registration_mode = check_registration_mode_enum(d.pop("registration_mode"))

        portal_client = cls(
            app=app,
            name=name,
            logo_url=logo_url,
            registration_mode=registration_mode,
        )

        portal_client.additional_properties = d
        return portal_client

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
