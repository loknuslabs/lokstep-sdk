from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.event_type_enum import check_event_type_enum
from ..models.event_type_enum import EventTypeEnum
from ..models.outcome_enum import check_outcome_enum
from ..models.outcome_enum import OutcomeEnum
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="GitHubSyncEvent")


@_attrs_define
class GitHubSyncEvent:
    """
    Attributes:
        id (UUID):
        repository (None | UUID):
        event_type (EventTypeEnum): * `issue_created` - Issue created
            * `issue_failed` - Issue creation failed
            * `issue_skipped` - Issue skipped
            * `status_synced` - Status synced
            * `repository_refreshed` - Repository refreshed
            * `repository_failed` - Repository refresh failed
        outcome (OutcomeEnum): * `success` - Success
            * `failed` - Failed
        ticket_type (str):
        ticket_id (str):
        message (str):
        created_at (datetime.datetime):
    """

    id: UUID
    repository: None | UUID
    event_type: EventTypeEnum
    outcome: OutcomeEnum
    ticket_type: str
    ticket_id: str
    message: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        repository: None | str
        if isinstance(self.repository, UUID):
            repository = str(self.repository)
        else:
            repository = self.repository

        event_type: str = self.event_type

        outcome: str = self.outcome

        ticket_type = self.ticket_type

        ticket_id = self.ticket_id

        message = self.message

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "repository": repository,
                "event_type": event_type,
                "outcome": outcome,
                "ticket_type": ticket_type,
                "ticket_id": ticket_id,
                "message": message,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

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

        event_type = check_event_type_enum(d.pop("event_type"))

        outcome = check_outcome_enum(d.pop("outcome"))

        ticket_type = d.pop("ticket_type")

        ticket_id = d.pop("ticket_id")

        message = d.pop("message")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        git_hub_sync_event = cls(
            id=id,
            repository=repository,
            event_type=event_type,
            outcome=outcome,
            ticket_type=ticket_type,
            ticket_id=ticket_id,
            message=message,
            created_at=created_at,
        )

        git_hub_sync_event.additional_properties = d
        return git_hub_sync_event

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
