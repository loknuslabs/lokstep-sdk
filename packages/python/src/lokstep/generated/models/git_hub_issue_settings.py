from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.enabled_sources_enum import check_enabled_sources_enum
from ..models.enabled_sources_enum import EnabledSourcesEnum
from ..models.mode_enum import check_mode_enum
from ..models.mode_enum import ModeEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="GitHubIssueSettings")


@_attrs_define
class GitHubIssueSettings:
    """
    Attributes:
        id (UUID):
        app (UUID):
        updated_at (datetime.datetime):
        mode (ModeEnum | Unset): * `manual` - Manual
            * `automatic` - Automatic
            * `rules` - Rules
        default_repository (None | Unset | UUID):
        enabled_sources (list[EnabledSourcesEnum] | Unset):
        default_labels (list[str] | Unset):
        default_assignees (list[str] | Unset):
        title_prefix (str | Unset):
        include_reporter (bool | Unset):
        include_attachment_links (bool | Unset):
        sync_status_enabled (bool | Unset):
        status_mapping (Any | Unset):
    """

    id: UUID
    app: UUID
    updated_at: datetime.datetime
    mode: ModeEnum | Unset = UNSET
    default_repository: None | Unset | UUID = UNSET
    enabled_sources: list[EnabledSourcesEnum] | Unset = UNSET
    default_labels: list[str] | Unset = UNSET
    default_assignees: list[str] | Unset = UNSET
    title_prefix: str | Unset = UNSET
    include_reporter: bool | Unset = UNSET
    include_attachment_links: bool | Unset = UNSET
    sync_status_enabled: bool | Unset = UNSET
    status_mapping: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        updated_at = self.updated_at.isoformat()

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode

        default_repository: None | str | Unset
        if isinstance(self.default_repository, Unset):
            default_repository = UNSET
        elif isinstance(self.default_repository, UUID):
            default_repository = str(self.default_repository)
        else:
            default_repository = self.default_repository

        enabled_sources: list[str] | Unset = UNSET
        if not isinstance(self.enabled_sources, Unset):
            enabled_sources = []
            for enabled_sources_item_data in self.enabled_sources:
                enabled_sources_item: str = enabled_sources_item_data
                enabled_sources.append(enabled_sources_item)

        default_labels: list[str] | Unset = UNSET
        if not isinstance(self.default_labels, Unset):
            default_labels = self.default_labels

        default_assignees: list[str] | Unset = UNSET
        if not isinstance(self.default_assignees, Unset):
            default_assignees = self.default_assignees

        title_prefix = self.title_prefix

        include_reporter = self.include_reporter

        include_attachment_links = self.include_attachment_links

        sync_status_enabled = self.sync_status_enabled

        status_mapping = self.status_mapping

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "updated_at": updated_at,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode
        if default_repository is not UNSET:
            field_dict["default_repository"] = default_repository
        if enabled_sources is not UNSET:
            field_dict["enabled_sources"] = enabled_sources
        if default_labels is not UNSET:
            field_dict["default_labels"] = default_labels
        if default_assignees is not UNSET:
            field_dict["default_assignees"] = default_assignees
        if title_prefix is not UNSET:
            field_dict["title_prefix"] = title_prefix
        if include_reporter is not UNSET:
            field_dict["include_reporter"] = include_reporter
        if include_attachment_links is not UNSET:
            field_dict["include_attachment_links"] = include_attachment_links
        if sync_status_enabled is not UNSET:
            field_dict["sync_status_enabled"] = sync_status_enabled
        if status_mapping is not UNSET:
            field_dict["status_mapping"] = status_mapping

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _mode = d.pop("mode", UNSET)
        mode: ModeEnum | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = check_mode_enum(_mode)

        def _parse_default_repository(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_repository_type_0 = UUID(data)

                return default_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        default_repository = _parse_default_repository(d.pop("default_repository", UNSET))

        _enabled_sources = d.pop("enabled_sources", UNSET)
        enabled_sources: list[EnabledSourcesEnum] | Unset = UNSET
        if _enabled_sources is not UNSET:
            enabled_sources = []
            for enabled_sources_item_data in _enabled_sources:
                enabled_sources_item = check_enabled_sources_enum(enabled_sources_item_data)

                enabled_sources.append(enabled_sources_item)

        default_labels = cast(list[str], d.pop("default_labels", UNSET))

        default_assignees = cast(list[str], d.pop("default_assignees", UNSET))

        title_prefix = d.pop("title_prefix", UNSET)

        include_reporter = d.pop("include_reporter", UNSET)

        include_attachment_links = d.pop("include_attachment_links", UNSET)

        sync_status_enabled = d.pop("sync_status_enabled", UNSET)

        status_mapping = d.pop("status_mapping", UNSET)

        git_hub_issue_settings = cls(
            id=id,
            app=app,
            updated_at=updated_at,
            mode=mode,
            default_repository=default_repository,
            enabled_sources=enabled_sources,
            default_labels=default_labels,
            default_assignees=default_assignees,
            title_prefix=title_prefix,
            include_reporter=include_reporter,
            include_attachment_links=include_attachment_links,
            sync_status_enabled=sync_status_enabled,
            status_mapping=status_mapping,
        )

        git_hub_issue_settings.additional_properties = d
        return git_hub_issue_settings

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
