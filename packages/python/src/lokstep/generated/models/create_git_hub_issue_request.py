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


T = TypeVar("T", bound="CreateGitHubIssueRequest")


@_attrs_define
class CreateGitHubIssueRequest:
    """
    Attributes:
        repository (None | Unset | UUID): Defaults to the app's default repository.
        labels (list[str] | Unset):
        assignees (list[str] | Unset):
    """

    repository: None | Unset | UUID = UNSET
    labels: list[str] | Unset = UNSET
    assignees: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository: None | str | Unset
        if isinstance(self.repository, Unset):
            repository = UNSET
        elif isinstance(self.repository, UUID):
            repository = str(self.repository)
        else:
            repository = self.repository

        labels: list[str] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels

        assignees: list[str] | Unset = UNSET
        if not isinstance(self.assignees, Unset):
            assignees = self.assignees

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if repository is not UNSET:
            field_dict["repository"] = repository
        if labels is not UNSET:
            field_dict["labels"] = labels
        if assignees is not UNSET:
            field_dict["assignees"] = assignees

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.repository, Unset):
            if isinstance(self.repository, UUID):
                files.append(("repository", (None, str(self.repository), "text/plain")))
            else:
                files.append(("repository", (None, str(self.repository).encode(), "text/plain")))

        if not isinstance(self.labels, Unset):
            for labels_item_element in self.labels:
                files.append(("labels", (None, str(labels_item_element).encode(), "text/plain")))

        if not isinstance(self.assignees, Unset):
            for assignees_item_element in self.assignees:
                files.append(
                    ("assignees", (None, str(assignees_item_element).encode(), "text/plain"))
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_repository(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_type_0 = UUID(data)

                return repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository = _parse_repository(d.pop("repository", UNSET))

        labels = cast(list[str], d.pop("labels", UNSET))

        assignees = cast(list[str], d.pop("assignees", UNSET))

        create_git_hub_issue_request = cls(
            repository=repository,
            labels=labels,
            assignees=assignees,
        )

        create_git_hub_issue_request.additional_properties = d
        return create_git_hub_issue_request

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
