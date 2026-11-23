from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID


T = TypeVar("T", bound="GitHubRepositoryCreateRequest")


@_attrs_define
class GitHubRepositoryCreateRequest:
    """
    Attributes:
        repository (str): Repository as owner/name or a https://github.com URL.
        token (str | Unset): Fine-grained personal access token. Stored encrypted and never returned.
        credential (None | Unset | UUID): Id of an existing GitHub App connection of the organization, used instead of a
            token.
        show_in_catalog (bool | None | Unset):
        is_primary (bool | None | Unset):
    """

    repository: str
    token: str | Unset = UNSET
    credential: None | Unset | UUID = UNSET
    show_in_catalog: bool | None | Unset = UNSET
    is_primary: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository = self.repository

        token = self.token

        credential: None | str | Unset
        if isinstance(self.credential, Unset):
            credential = UNSET
        elif isinstance(self.credential, UUID):
            credential = str(self.credential)
        else:
            credential = self.credential

        show_in_catalog: bool | None | Unset
        if isinstance(self.show_in_catalog, Unset):
            show_in_catalog = UNSET
        else:
            show_in_catalog = self.show_in_catalog

        is_primary: bool | None | Unset
        if isinstance(self.is_primary, Unset):
            is_primary = UNSET
        else:
            is_primary = self.is_primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repository": repository,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token
        if credential is not UNSET:
            field_dict["credential"] = credential
        if show_in_catalog is not UNSET:
            field_dict["show_in_catalog"] = show_in_catalog
        if is_primary is not UNSET:
            field_dict["is_primary"] = is_primary

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("repository", (None, str(self.repository).encode(), "text/plain")))

        if not isinstance(self.token, Unset):
            files.append(("token", (None, str(self.token).encode(), "text/plain")))

        if not isinstance(self.credential, Unset):
            if isinstance(self.credential, UUID):
                files.append(("credential", (None, str(self.credential), "text/plain")))
            else:
                files.append(("credential", (None, str(self.credential).encode(), "text/plain")))

        if not isinstance(self.show_in_catalog, Unset):
            if isinstance(self.show_in_catalog, bool):
                files.append(
                    ("show_in_catalog", (None, str(self.show_in_catalog).encode(), "text/plain"))
                )
            else:
                files.append(
                    ("show_in_catalog", (None, str(self.show_in_catalog).encode(), "text/plain"))
                )

        if not isinstance(self.is_primary, Unset):
            if isinstance(self.is_primary, bool):
                files.append(("is_primary", (None, str(self.is_primary).encode(), "text/plain")))
            else:
                files.append(("is_primary", (None, str(self.is_primary).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository = d.pop("repository")

        token = d.pop("token", UNSET)

        def _parse_credential(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credential_type_0 = UUID(data)

                return credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        credential = _parse_credential(d.pop("credential", UNSET))

        def _parse_show_in_catalog(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_in_catalog = _parse_show_in_catalog(d.pop("show_in_catalog", UNSET))

        def _parse_is_primary(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_primary = _parse_is_primary(d.pop("is_primary", UNSET))

        git_hub_repository_create_request = cls(
            repository=repository,
            token=token,
            credential=credential,
            show_in_catalog=show_in_catalog,
            is_primary=is_primary,
        )

        git_hub_repository_create_request.additional_properties = d
        return git_hub_repository_create_request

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
