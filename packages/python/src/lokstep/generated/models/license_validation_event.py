from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LicenseValidationEvent")


@_attrs_define
class LicenseValidationEvent:
    """Admin view of a validation call. The license appears only as its last four characters.

    A plain Serializer on purpose: ``core`` expands related objects in every ModelSerializer, and the expansion of
    ``activation`` would include its license, whose primary key is the full key.

        Attributes:
            id (UUID):
            at (datetime.datetime):
            outcome (str):
            license_last4 (str):
            build (None | UUID):
            activation (int | None):
            installation_id (str):
            dev_mode (bool):
            ip (None | str):
    """

    id: UUID
    at: datetime.datetime
    outcome: str
    license_last4: str
    build: None | UUID
    activation: int | None
    installation_id: str
    dev_mode: bool
    ip: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        at = self.at.isoformat()

        outcome = self.outcome

        license_last4 = self.license_last4

        build: None | str
        if isinstance(self.build, UUID):
            build = str(self.build)
        else:
            build = self.build

        activation: int | None
        activation = self.activation

        installation_id = self.installation_id

        dev_mode = self.dev_mode

        ip: None | str
        ip = self.ip

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "at": at,
                "outcome": outcome,
                "license_last4": license_last4,
                "build": build,
                "activation": activation,
                "installation_id": installation_id,
                "dev_mode": dev_mode,
                "ip": ip,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        at = datetime.datetime.fromisoformat(d.pop("at"))

        outcome = d.pop("outcome")

        license_last4 = d.pop("license_last4")

        def _parse_build(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                build_type_0 = UUID(data)

                return build_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        build = _parse_build(d.pop("build"))

        def _parse_activation(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        activation = _parse_activation(d.pop("activation"))

        installation_id = d.pop("installation_id")

        dev_mode = d.pop("dev_mode")

        def _parse_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ip = _parse_ip(d.pop("ip"))

        license_validation_event = cls(
            id=id,
            at=at,
            outcome=outcome,
            license_last4=license_last4,
            build=build,
            activation=activation,
            installation_id=installation_id,
            dev_mode=dev_mode,
            ip=ip,
        )

        license_validation_event.additional_properties = d
        return license_validation_event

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
