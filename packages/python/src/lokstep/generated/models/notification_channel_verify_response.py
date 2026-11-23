from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.notification_channel_verify_response_info import (
        NotificationChannelVerifyResponseInfo,
    )


T = TypeVar("T", bound="NotificationChannelVerifyResponse")


@_attrs_define
class NotificationChannelVerifyResponse:
    """
    Attributes:
        ok (bool):
        detail (str):
        info (NotificationChannelVerifyResponseInfo | Unset):
    """

    ok: bool
    detail: str
    info: NotificationChannelVerifyResponseInfo | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_channel_verify_response_info import (
            NotificationChannelVerifyResponseInfo,
        )  # noqa: PLC0415

        ok = self.ok

        detail = self.detail

        info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ok": ok,
                "detail": detail,
            }
        )
        if info is not UNSET:
            field_dict["info"] = info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_channel_verify_response_info import (
            NotificationChannelVerifyResponseInfo,
        )  # noqa: PLC0415

        d = dict(src_dict)
        ok = d.pop("ok")

        detail = d.pop("detail")

        _info = d.pop("info", UNSET)
        info: NotificationChannelVerifyResponseInfo | Unset
        if isinstance(_info, Unset):
            info = UNSET
        else:
            info = NotificationChannelVerifyResponseInfo.from_dict(_info)

        notification_channel_verify_response = cls(
            ok=ok,
            detail=detail,
            info=info,
        )

        notification_channel_verify_response.additional_properties = d
        return notification_channel_verify_response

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
