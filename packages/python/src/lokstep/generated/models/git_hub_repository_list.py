from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.git_hub_repository import GitHubRepository


T = TypeVar("T", bound="GitHubRepositoryList")


@_attrs_define
class GitHubRepositoryList:
    """Envelope for the repository list. ``limit`` and ``used`` let clients show remaining capacity.

    Attributes:
        limit (int):
        used (int):
        issue_sync_available (bool):
        results (list[GitHubRepository]):
    """

    limit: int
    used: int
    issue_sync_available: bool
    results: list[GitHubRepository]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.git_hub_repository import GitHubRepository  # noqa: PLC0415

        limit = self.limit

        used = self.used

        issue_sync_available = self.issue_sync_available

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limit": limit,
                "used": used,
                "issue_sync_available": issue_sync_available,
                "results": results,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_hub_repository import GitHubRepository  # noqa: PLC0415

        d = dict(src_dict)
        limit = d.pop("limit")

        used = d.pop("used")

        issue_sync_available = d.pop("issue_sync_available")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = GitHubRepository.from_dict(results_item_data)

            results.append(results_item)

        git_hub_repository_list = cls(
            limit=limit,
            used=used,
            issue_sync_available=issue_sync_available,
            results=results,
        )

        git_hub_repository_list.additional_properties = d
        return git_hub_repository_list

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
