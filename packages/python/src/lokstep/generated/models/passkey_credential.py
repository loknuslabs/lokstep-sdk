from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime


T = TypeVar("T", bound="PasskeyCredential")


@_attrs_define
class PasskeyCredential:
    """
    Attributes:
        id (int):
        credential_id (str):
        rp_id (str):
        user_handle (str):
        created_at (datetime.datetime):
        sign_count (int | Unset):
        last_used (datetime.datetime | None | Unset):
    """

    id: int
    credential_id: str
    rp_id: str
    user_handle: str
    created_at: datetime.datetime
    sign_count: int | Unset = UNSET
    last_used: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        credential_id = self.credential_id

        rp_id = self.rp_id

        user_handle = self.user_handle

        created_at = self.created_at.isoformat()

        sign_count = self.sign_count

        last_used: None | str | Unset
        if isinstance(self.last_used, Unset):
            last_used = UNSET
        elif isinstance(self.last_used, datetime.datetime):
            last_used = self.last_used.isoformat()
        else:
            last_used = self.last_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "credential_id": credential_id,
                "rp_id": rp_id,
                "user_handle": user_handle,
                "created_at": created_at,
            }
        )
        if sign_count is not UNSET:
            field_dict["sign_count"] = sign_count
        if last_used is not UNSET:
            field_dict["last_used"] = last_used

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        credential_id = d.pop("credential_id")

        rp_id = d.pop("rp_id")

        user_handle = d.pop("user_handle")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        sign_count = d.pop("sign_count", UNSET)

        def _parse_last_used(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_used = _parse_last_used(d.pop("last_used", UNSET))

        passkey_credential = cls(
            id=id,
            credential_id=credential_id,
            rp_id=rp_id,
            user_handle=user_handle,
            created_at=created_at,
            sign_count=sign_count,
            last_used=last_used,
        )

        passkey_credential.additional_properties = d
        return passkey_credential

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
