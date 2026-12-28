from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfirmIdentityRequestRequest")


@_attrs_define
class ConfirmIdentityRequestRequest:
    """
    Attributes:
        totp_token (str | Unset):
        session_id (str | Unset): From `auth/confirm/passkey`. Passkey only.
        passkey_response (Any | Unset):
        backup_code (str | Unset):
        password (str | Unset): Accepted only when the user has no two-factor method.
    """

    totp_token: str | Unset = UNSET
    session_id: str | Unset = UNSET
    passkey_response: Any | Unset = UNSET
    backup_code: str | Unset = UNSET
    password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        totp_token = self.totp_token

        session_id = self.session_id

        passkey_response = self.passkey_response

        backup_code = self.backup_code

        password = self.password

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if totp_token is not UNSET:
            field_dict["totp_token"] = totp_token
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if passkey_response is not UNSET:
            field_dict["passkey_response"] = passkey_response
        if backup_code is not UNSET:
            field_dict["backup_code"] = backup_code
        if password is not UNSET:
            field_dict["password"] = password

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.totp_token, Unset):
            files.append(("totp_token", (None, str(self.totp_token).encode(), "text/plain")))

        if not isinstance(self.session_id, Unset):
            files.append(("session_id", (None, str(self.session_id).encode(), "text/plain")))

        if not isinstance(self.passkey_response, Unset):
            files.append(
                ("passkey_response", (None, str(self.passkey_response).encode(), "text/plain"))
            )

        if not isinstance(self.backup_code, Unset):
            files.append(("backup_code", (None, str(self.backup_code).encode(), "text/plain")))

        if not isinstance(self.password, Unset):
            files.append(("password", (None, str(self.password).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        totp_token = d.pop("totp_token", UNSET)

        session_id = d.pop("session_id", UNSET)

        passkey_response = d.pop("passkey_response", UNSET)

        backup_code = d.pop("backup_code", UNSET)

        password = d.pop("password", UNSET)

        confirm_identity_request_request = cls(
            totp_token=totp_token,
            session_id=session_id,
            passkey_response=passkey_response,
            backup_code=backup_code,
            password=password,
        )

        confirm_identity_request_request.additional_properties = d
        return confirm_identity_request_request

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
