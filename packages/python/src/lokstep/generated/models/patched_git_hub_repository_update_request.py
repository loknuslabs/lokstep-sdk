from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset


T = TypeVar("T", bound="PatchedGitHubRepositoryUpdateRequest")


@_attrs_define
class PatchedGitHubRepositoryUpdateRequest:
    """
    Attributes:
        show_in_catalog (bool | Unset):
        is_primary (bool | Unset):
        token (str | Unset): Replace the stored token. Stored encrypted and never returned.
    """

    show_in_catalog: bool | Unset = UNSET
    is_primary: bool | Unset = UNSET
    token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        show_in_catalog = self.show_in_catalog

        is_primary = self.is_primary

        token = self.token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if show_in_catalog is not UNSET:
            field_dict["show_in_catalog"] = show_in_catalog
        if is_primary is not UNSET:
            field_dict["is_primary"] = is_primary
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.show_in_catalog, Unset):
            files.append(
                ("show_in_catalog", (None, str(self.show_in_catalog).encode(), "text/plain"))
            )

        if not isinstance(self.is_primary, Unset):
            files.append(("is_primary", (None, str(self.is_primary).encode(), "text/plain")))

        if not isinstance(self.token, Unset):
            files.append(("token", (None, str(self.token).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        show_in_catalog = d.pop("show_in_catalog", UNSET)

        is_primary = d.pop("is_primary", UNSET)

        token = d.pop("token", UNSET)

        patched_git_hub_repository_update_request = cls(
            show_in_catalog=show_in_catalog,
            is_primary=is_primary,
            token=token,
        )

        patched_git_hub_repository_update_request.additional_properties = d
        return patched_git_hub_repository_update_request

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
