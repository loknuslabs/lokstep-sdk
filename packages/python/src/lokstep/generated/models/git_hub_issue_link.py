from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.created_via_enum import check_created_via_enum
from ..models.created_via_enum import CreatedViaEnum
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="GitHubIssueLink")


@_attrs_define
class GitHubIssueLink:
    """
    Attributes:
        id (UUID):
        app (UUID):
        source_type (str):
        ticket_id (UUID):
        ticket_title (str):
        repository (None | UUID):
        repository_full_name (str):
        issue_number (int | None):
        issue_url (str):
        remote_state (str):
        state_reason (str):
        remote_assignees (Any):
        last_synced_at (datetime.datetime | None):
        last_sync_error (str):
        created_via (CreatedViaEnum): * `manual` - Manual
            * `automatic` - Automatic
            * `rule` - Rule
        created_by (int | None):
        is_pending (bool):
        created_at (datetime.datetime):
    """

    id: UUID
    app: UUID
    source_type: str
    ticket_id: UUID
    ticket_title: str
    repository: None | UUID
    repository_full_name: str
    issue_number: int | None
    issue_url: str
    remote_state: str
    state_reason: str
    remote_assignees: Any
    last_synced_at: datetime.datetime | None
    last_sync_error: str
    created_via: CreatedViaEnum
    created_by: int | None
    is_pending: bool
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        source_type = self.source_type

        ticket_id = str(self.ticket_id)

        ticket_title = self.ticket_title

        repository: None | str
        if isinstance(self.repository, UUID):
            repository = str(self.repository)
        else:
            repository = self.repository

        repository_full_name = self.repository_full_name

        issue_number: int | None
        issue_number = self.issue_number

        issue_url = self.issue_url

        remote_state = self.remote_state

        state_reason = self.state_reason

        remote_assignees = self.remote_assignees

        last_synced_at: None | str
        if isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        last_sync_error = self.last_sync_error

        created_via: str = self.created_via

        created_by: int | None
        created_by = self.created_by

        is_pending = self.is_pending

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "source_type": source_type,
                "ticket_id": ticket_id,
                "ticket_title": ticket_title,
                "repository": repository,
                "repository_full_name": repository_full_name,
                "issue_number": issue_number,
                "issue_url": issue_url,
                "remote_state": remote_state,
                "state_reason": state_reason,
                "remote_assignees": remote_assignees,
                "last_synced_at": last_synced_at,
                "last_sync_error": last_sync_error,
                "created_via": created_via,
                "created_by": created_by,
                "is_pending": is_pending,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        source_type = d.pop("source_type")

        ticket_id = UUID(d.pop("ticket_id"))

        ticket_title = d.pop("ticket_title")

        def _parse_repository(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_type_0 = UUID(data)

                return repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        repository = _parse_repository(d.pop("repository"))

        repository_full_name = d.pop("repository_full_name")

        def _parse_issue_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        issue_number = _parse_issue_number(d.pop("issue_number"))

        issue_url = d.pop("issue_url")

        remote_state = d.pop("remote_state")

        state_reason = d.pop("state_reason")

        remote_assignees = d.pop("remote_assignees")

        def _parse_last_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at"))

        last_sync_error = d.pop("last_sync_error")

        created_via = check_created_via_enum(d.pop("created_via"))

        def _parse_created_by(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        created_by = _parse_created_by(d.pop("created_by"))

        is_pending = d.pop("is_pending")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        git_hub_issue_link = cls(
            id=id,
            app=app,
            source_type=source_type,
            ticket_id=ticket_id,
            ticket_title=ticket_title,
            repository=repository,
            repository_full_name=repository_full_name,
            issue_number=issue_number,
            issue_url=issue_url,
            remote_state=remote_state,
            state_reason=state_reason,
            remote_assignees=remote_assignees,
            last_synced_at=last_synced_at,
            last_sync_error=last_sync_error,
            created_via=created_via,
            created_by=created_by,
            is_pending=is_pending,
            created_at=created_at,
        )

        git_hub_issue_link.additional_properties = d
        return git_hub_issue_link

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
