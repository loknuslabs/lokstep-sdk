from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kind_enum import check_kind_enum
from ..models.kind_enum import KindEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
    from ..models.public_git_hub_repository import PublicGitHubRepository


T = TypeVar("T", bound="AppLink")


@_attrs_define
class AppLink:
    """
    Attributes:
        kind (KindEnum): * `github` - GitHub
            * `documentation` - Documentation
            * `package` - Package
            * `download` - Download
            * `other` - Other
        url (str):
        repository (None | PublicGitHubRepository):
        id (UUID | Unset):
        label (str | Unset):  Default: ''.
        sort_order (int | Unset):
    """

    kind: KindEnum
    url: str
    repository: None | PublicGitHubRepository
    id: UUID | Unset = UNSET
    label: str | Unset = ""
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.public_git_hub_repository import PublicGitHubRepository  # noqa: PLC0415

        kind: str = self.kind

        url = self.url

        repository: dict[str, Any] | None
        if isinstance(self.repository, PublicGitHubRepository):
            repository = self.repository.to_dict()
        else:
            repository = self.repository

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        label = self.label

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "url": url,
                "repository": repository,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.public_git_hub_repository import PublicGitHubRepository  # noqa: PLC0415

        d = dict(src_dict)
        kind = check_kind_enum(d.pop("kind"))

        url = d.pop("url")

        def _parse_repository(data: object) -> None | PublicGitHubRepository:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_type_1 = PublicGitHubRepository.from_dict(data)

                return repository_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicGitHubRepository, data)

        repository = _parse_repository(d.pop("repository"))

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        label = d.pop("label", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        app_link = cls(
            kind=kind,
            url=url,
            repository=repository,
            id=id,
            label=label,
            sort_order=sort_order,
        )

        app_link.additional_properties = d
        return app_link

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
