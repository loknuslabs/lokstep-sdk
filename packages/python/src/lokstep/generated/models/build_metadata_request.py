from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BuildMetadataRequest")


@_attrs_define
class BuildMetadataRequest:
    """Provenance reported by CI. Recorded for CI key builds only; OIDC builds take it from the token's claims.

    Attributes:
        source_repository (str | Unset):
        source_ref (str | Unset):
        source_sha (str | Unset):
        workflow (str | Unset):
        run_id (str | Unset):
    """

    source_repository: str | Unset = UNSET
    source_ref: str | Unset = UNSET
    source_sha: str | Unset = UNSET
    workflow: str | Unset = UNSET
    run_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_repository = self.source_repository

        source_ref = self.source_ref

        source_sha = self.source_sha

        workflow = self.workflow

        run_id = self.run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_repository is not UNSET:
            field_dict["source_repository"] = source_repository
        if source_ref is not UNSET:
            field_dict["source_ref"] = source_ref
        if source_sha is not UNSET:
            field_dict["source_sha"] = source_sha
        if workflow is not UNSET:
            field_dict["workflow"] = workflow
        if run_id is not UNSET:
            field_dict["run_id"] = run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_repository = d.pop("source_repository", UNSET)

        source_ref = d.pop("source_ref", UNSET)

        source_sha = d.pop("source_sha", UNSET)

        workflow = d.pop("workflow", UNSET)

        run_id = d.pop("run_id", UNSET)

        build_metadata_request = cls(
            source_repository=source_repository,
            source_ref=source_ref,
            source_sha=source_sha,
            workflow=workflow,
            run_id=run_id,
        )

        build_metadata_request.additional_properties = d
        return build_metadata_request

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
