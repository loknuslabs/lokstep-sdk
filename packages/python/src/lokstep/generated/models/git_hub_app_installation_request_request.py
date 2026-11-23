from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="GitHubAppInstallationRequestRequest")


@_attrs_define
class GitHubAppInstallationRequestRequest:
    """
    Attributes:
        installation_id (int):
        state (str):
        code (str | Unset):
    """

    installation_id: int
    state: str
    code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        installation_id = self.installation_id

        state = self.state

        code = self.code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "installation_id": installation_id,
                "state": state,
            }
        )
        if code is not UNSET:
            field_dict["code"] = code

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("installation_id", (None, str(self.installation_id).encode(), "text/plain")))

        files.append(("state", (None, str(self.state).encode(), "text/plain")))

        if not isinstance(self.code, Unset):
            files.append(("code", (None, str(self.code).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        installation_id = d.pop("installation_id")

        state = d.pop("state")

        code = d.pop("code", UNSET)

        git_hub_app_installation_request_request = cls(
            installation_id=installation_id,
            state=state,
            code=code,
        )

        git_hub_app_installation_request_request.additional_properties = d
        return git_hub_app_installation_request_request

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
