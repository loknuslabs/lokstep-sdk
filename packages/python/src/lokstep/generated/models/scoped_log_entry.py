from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scoped_log_entry_scope_enum import (
    ScopedLogEntryScopeEnum,
    check_scoped_log_entry_scope_enum,
)

if TYPE_CHECKING:
    from ..models.scoped_log_entry_actor import ScopedLogEntryActor


T = TypeVar("T", bound="ScopedLogEntry")


@_attrs_define
class ScopedLogEntry:
    """
    Attributes:
        id (int):
        timestamp (datetime.datetime):
        scope (ScopedLogEntryScopeEnum): * `platform` - Platform
            * `organization` - Organization
            * `application` - Application
        event (str):
        action (str):
        actor (ScopedLogEntryActor):
        object_type (None | str):
        object_id (str):
        object_repr (str):
        changes (Any):
        organization_id (None | UUID):
        organization_name (str):
        app_id (None | UUID):
        app_name (str):
        remote_addr (None | str):
    """

    id: int
    timestamp: datetime.datetime
    scope: ScopedLogEntryScopeEnum
    event: str
    action: str
    actor: ScopedLogEntryActor
    object_type: None | str
    object_id: str
    object_repr: str
    changes: Any
    organization_id: None | UUID
    organization_name: str
    app_id: None | UUID
    app_name: str
    remote_addr: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        timestamp = self.timestamp.isoformat()

        scope: str = self.scope

        event = self.event

        action = self.action

        actor = self.actor.to_dict()

        object_type: None | str
        object_type = self.object_type

        object_id = self.object_id

        object_repr = self.object_repr

        changes = self.changes

        organization_id: None | str
        if isinstance(self.organization_id, UUID):
            organization_id = str(self.organization_id)
        else:
            organization_id = self.organization_id

        organization_name = self.organization_name

        app_id: None | str
        if isinstance(self.app_id, UUID):
            app_id = str(self.app_id)
        else:
            app_id = self.app_id

        app_name = self.app_name

        remote_addr: None | str
        remote_addr = self.remote_addr

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "timestamp": timestamp,
                "scope": scope,
                "event": event,
                "action": action,
                "actor": actor,
                "object_type": object_type,
                "object_id": object_id,
                "object_repr": object_repr,
                "changes": changes,
                "organization_id": organization_id,
                "organization_name": organization_name,
                "app_id": app_id,
                "app_name": app_name,
                "remote_addr": remote_addr,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scoped_log_entry_actor import ScopedLogEntryActor  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        scope = check_scoped_log_entry_scope_enum(d.pop("scope"))

        event = d.pop("event")

        action = d.pop("action")

        actor = ScopedLogEntryActor.from_dict(d.pop("actor"))

        def _parse_object_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        object_type = _parse_object_type(d.pop("object_type"))

        object_id = d.pop("object_id")

        object_repr = d.pop("object_repr")

        changes = d.pop("changes")

        def _parse_organization_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                organization_id_type_0 = UUID(data)

                return organization_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        organization_id = _parse_organization_id(d.pop("organization_id"))

        organization_name = d.pop("organization_name")

        def _parse_app_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_id_type_0 = UUID(data)

                return app_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        app_id = _parse_app_id(d.pop("app_id"))

        app_name = d.pop("app_name")

        def _parse_remote_addr(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remote_addr = _parse_remote_addr(d.pop("remote_addr"))

        scoped_log_entry = cls(
            id=id,
            timestamp=timestamp,
            scope=scope,
            event=event,
            action=action,
            actor=actor,
            object_type=object_type,
            object_id=object_id,
            object_repr=object_repr,
            changes=changes,
            organization_id=organization_id,
            organization_name=organization_name,
            app_id=app_id,
            app_name=app_name,
            remote_addr=remote_addr,
        )

        scoped_log_entry.additional_properties = d
        return scoped_log_entry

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
