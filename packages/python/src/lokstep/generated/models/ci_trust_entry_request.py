from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CITrustEntryRequest")


@_attrs_define
class CITrustEntryRequest:
    """
    Attributes:
        repository (UUID): An AppGitHubRepository linked to this app.
        allowed_refs (list[str]): Ref globs such as refs/tags/v* or refs/heads/main. At least one.
        allowed_channels (list[str]):
        allowed_workflows (list[str] | Unset): Workflow paths: .github/workflows/<file> in this repository, or
            <owner>/<repo>/.github/workflows/<file>[@<ref glob>]. Empty allows any workflow.
    """

    repository: UUID
    allowed_refs: list[str]
    allowed_channels: list[str]
    allowed_workflows: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository = str(self.repository)

        allowed_refs = self.allowed_refs

        allowed_channels = self.allowed_channels

        allowed_workflows: list[str] | Unset = UNSET
        if not isinstance(self.allowed_workflows, Unset):
            allowed_workflows = self.allowed_workflows

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repository": repository,
                "allowed_refs": allowed_refs,
                "allowed_channels": allowed_channels,
            }
        )
        if allowed_workflows is not UNSET:
            field_dict["allowed_workflows"] = allowed_workflows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository = UUID(d.pop("repository"))

        allowed_refs = cast(list[str], d.pop("allowed_refs"))

        allowed_channels = cast(list[str], d.pop("allowed_channels"))

        allowed_workflows = cast(list[str], d.pop("allowed_workflows", UNSET))

        ci_trust_entry_request = cls(
            repository=repository,
            allowed_refs=allowed_refs,
            allowed_channels=allowed_channels,
            allowed_workflows=allowed_workflows,
        )

        ci_trust_entry_request.additional_properties = d
        return ci_trust_entry_request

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
