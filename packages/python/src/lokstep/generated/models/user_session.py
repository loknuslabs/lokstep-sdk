from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_session_kind_enum import UserSessionKindEnum, check_user_session_kind_enum
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserSession")


@_attrs_define
class UserSession:
    """
    Attributes:
        id (UUID):
        created_at (datetime.datetime):
        is_current (bool):
        kind (UserSessionKindEnum | Unset): * `api` - API
            * `admin` - Django admin
            * `browser` - Browser
        device_name (str | Unset):
        ip_address (None | str | Unset):
        user_agent (str | Unset):
        last_seen_at (datetime.datetime | Unset):
        expires_at (datetime.datetime | None | Unset):
    """

    id: UUID
    created_at: datetime.datetime
    is_current: bool
    kind: UserSessionKindEnum | Unset = UNSET
    device_name: str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    user_agent: str | Unset = UNSET
    last_seen_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        created_at = self.created_at.isoformat()

        is_current = self.is_current

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        device_name = self.device_name

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        user_agent = self.user_agent

        last_seen_at: str | Unset = UNSET
        if not isinstance(self.last_seen_at, Unset):
            last_seen_at = self.last_seen_at.isoformat()

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "created_at": created_at,
                "is_current": is_current,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if device_name is not UNSET:
            field_dict["device_name"] = device_name
        if ip_address is not UNSET:
            field_dict["ip_address"] = ip_address
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent
        if last_seen_at is not UNSET:
            field_dict["last_seen_at"] = last_seen_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        is_current = d.pop("is_current")

        _kind = d.pop("kind", UNSET)
        kind: UserSessionKindEnum | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_user_session_kind_enum(_kind)

        device_name = d.pop("device_name", UNSET)

        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ip_address", UNSET))

        user_agent = d.pop("user_agent", UNSET)

        _last_seen_at = d.pop("last_seen_at", UNSET)
        last_seen_at: datetime.datetime | Unset
        if isinstance(_last_seen_at, Unset):
            last_seen_at = UNSET
        else:
            last_seen_at = datetime.datetime.fromisoformat(_last_seen_at)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        user_session = cls(
            id=id,
            created_at=created_at,
            is_current=is_current,
            kind=kind,
            device_name=device_name,
            ip_address=ip_address,
            user_agent=user_agent,
            last_seen_at=last_seen_at,
            expires_at=expires_at,
        )

        user_session.additional_properties = d
        return user_session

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
