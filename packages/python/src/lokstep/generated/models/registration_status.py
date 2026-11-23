from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RegistrationStatus")


@_attrs_define
class RegistrationStatus:
    """Whether and how people can register for an application. Deliberately carries no app or org details.

    Attributes:
        app (UUID):
        mode (str): One of `private`, `beta` or `public`.
        accepting_registration (bool):
        requires_invitation (bool):
        message (str):
    """

    app: UUID
    mode: str
    accepting_registration: bool
    requires_invitation: bool
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        mode = self.mode

        accepting_registration = self.accepting_registration

        requires_invitation = self.requires_invitation

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
                "mode": mode,
                "accepting_registration": accepting_registration,
                "requires_invitation": requires_invitation,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        mode = d.pop("mode")

        accepting_registration = d.pop("accepting_registration")

        requires_invitation = d.pop("requires_invitation")

        message = d.pop("message")

        registration_status = cls(
            app=app,
            mode=mode,
            accepting_registration=accepting_registration,
            requires_invitation=requires_invitation,
            message=message,
        )

        registration_status.additional_properties = d
        return registration_status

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
