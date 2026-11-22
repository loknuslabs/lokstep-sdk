from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.provider_enum import check_provider_enum
from ..models.provider_enum import ProviderEnum
from ..models.sync_direction_enum import check_sync_direction_enum
from ..models.sync_direction_enum import SyncDirectionEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="ExternalSystemLink")


@_attrs_define
class ExternalSystemLink:
    """
    Attributes:
        id (UUID):
        provider (ProviderEnum): * `github` - GitHub
            * `jira` - Jira
        external_id (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        feedback_item (None | Unset | UUID):
        support_ticket (None | Unset | UUID):
        feature_request (None | Unset | UUID):
        external_url (None | str | Unset):
        sync_direction (SyncDirectionEnum | Unset): * `inbound` - Inbound
            * `outbound` - Outbound
            * `bidirectional` - Bi-directional
        remote_status (str | Unset):
        remote_assignee (str | Unset):
        last_synced_at (datetime.datetime | None | Unset):
        last_sync_error (str | Unset):
    """

    id: UUID
    provider: ProviderEnum
    external_id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    feedback_item: None | Unset | UUID = UNSET
    support_ticket: None | Unset | UUID = UNSET
    feature_request: None | Unset | UUID = UNSET
    external_url: None | str | Unset = UNSET
    sync_direction: SyncDirectionEnum | Unset = UNSET
    remote_status: str | Unset = UNSET
    remote_assignee: str | Unset = UNSET
    last_synced_at: datetime.datetime | None | Unset = UNSET
    last_sync_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        provider: str = self.provider

        external_id = self.external_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        feedback_item: None | str | Unset
        if isinstance(self.feedback_item, Unset):
            feedback_item = UNSET
        elif isinstance(self.feedback_item, UUID):
            feedback_item = str(self.feedback_item)
        else:
            feedback_item = self.feedback_item

        support_ticket: None | str | Unset
        if isinstance(self.support_ticket, Unset):
            support_ticket = UNSET
        elif isinstance(self.support_ticket, UUID):
            support_ticket = str(self.support_ticket)
        else:
            support_ticket = self.support_ticket

        feature_request: None | str | Unset
        if isinstance(self.feature_request, Unset):
            feature_request = UNSET
        elif isinstance(self.feature_request, UUID):
            feature_request = str(self.feature_request)
        else:
            feature_request = self.feature_request

        external_url: None | str | Unset
        if isinstance(self.external_url, Unset):
            external_url = UNSET
        else:
            external_url = self.external_url

        sync_direction: str | Unset = UNSET
        if not isinstance(self.sync_direction, Unset):
            sync_direction = self.sync_direction

        remote_status = self.remote_status

        remote_assignee = self.remote_assignee

        last_synced_at: None | str | Unset
        if isinstance(self.last_synced_at, Unset):
            last_synced_at = UNSET
        elif isinstance(self.last_synced_at, datetime.datetime):
            last_synced_at = self.last_synced_at.isoformat()
        else:
            last_synced_at = self.last_synced_at

        last_sync_error = self.last_sync_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "external_id": external_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if feedback_item is not UNSET:
            field_dict["feedback_item"] = feedback_item
        if support_ticket is not UNSET:
            field_dict["support_ticket"] = support_ticket
        if feature_request is not UNSET:
            field_dict["feature_request"] = feature_request
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if sync_direction is not UNSET:
            field_dict["sync_direction"] = sync_direction
        if remote_status is not UNSET:
            field_dict["remote_status"] = remote_status
        if remote_assignee is not UNSET:
            field_dict["remote_assignee"] = remote_assignee
        if last_synced_at is not UNSET:
            field_dict["last_synced_at"] = last_synced_at
        if last_sync_error is not UNSET:
            field_dict["last_sync_error"] = last_sync_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        provider = check_provider_enum(d.pop("provider"))

        external_id = d.pop("external_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_feedback_item(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feedback_item_type_0 = UUID(data)

                return feedback_item_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feedback_item = _parse_feedback_item(d.pop("feedback_item", UNSET))

        def _parse_support_ticket(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_ticket_type_0 = UUID(data)

                return support_ticket_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        support_ticket = _parse_support_ticket(d.pop("support_ticket", UNSET))

        def _parse_feature_request(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                feature_request_type_0 = UUID(data)

                return feature_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        feature_request = _parse_feature_request(d.pop("feature_request", UNSET))

        def _parse_external_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_url = _parse_external_url(d.pop("external_url", UNSET))

        _sync_direction = d.pop("sync_direction", UNSET)
        sync_direction: SyncDirectionEnum | Unset
        if isinstance(_sync_direction, Unset):
            sync_direction = UNSET
        else:
            sync_direction = check_sync_direction_enum(_sync_direction)

        remote_status = d.pop("remote_status", UNSET)

        remote_assignee = d.pop("remote_assignee", UNSET)

        def _parse_last_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_synced_at = _parse_last_synced_at(d.pop("last_synced_at", UNSET))

        last_sync_error = d.pop("last_sync_error", UNSET)

        external_system_link = cls(
            id=id,
            provider=provider,
            external_id=external_id,
            created_at=created_at,
            updated_at=updated_at,
            feedback_item=feedback_item,
            support_ticket=support_ticket,
            feature_request=feature_request,
            external_url=external_url,
            sync_direction=sync_direction,
            remote_status=remote_status,
            remote_assignee=remote_assignee,
            last_synced_at=last_synced_at,
            last_sync_error=last_sync_error,
        )

        external_system_link.additional_properties = d
        return external_system_link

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
