from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.remembered_device import RememberedDevice
    from ..models.user_session import UserSession


T = TypeVar("T", bound="SessionListResponse")


@_attrs_define
class SessionListResponse:
    """
    Attributes:
        count (int):
        sessions (list[UserSession]):
        remembered_devices (list[RememberedDevice]):
    """

    count: int
    sessions: list[UserSession]
    remembered_devices: list[RememberedDevice]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)

        remembered_devices = []
        for remembered_devices_item_data in self.remembered_devices:
            remembered_devices_item = remembered_devices_item_data.to_dict()
            remembered_devices.append(remembered_devices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "sessions": sessions,
                "remembered_devices": remembered_devices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.remembered_device import RememberedDevice  # noqa: PLC0415
        from ..models.user_session import UserSession  # noqa: PLC0415

        d = dict(src_dict)
        count = d.pop("count")

        sessions = []
        _sessions = d.pop("sessions")
        for sessions_item_data in _sessions:
            sessions_item = UserSession.from_dict(sessions_item_data)

            sessions.append(sessions_item)

        remembered_devices = []
        _remembered_devices = d.pop("remembered_devices")
        for remembered_devices_item_data in _remembered_devices:
            remembered_devices_item = RememberedDevice.from_dict(remembered_devices_item_data)

            remembered_devices.append(remembered_devices_item)

        session_list_response = cls(
            count=count,
            sessions=sessions,
            remembered_devices=remembered_devices,
        )

        session_list_response.additional_properties = d
        return session_list_response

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
