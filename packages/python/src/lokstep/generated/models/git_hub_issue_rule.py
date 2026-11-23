from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.action_enum import ActionEnum
from ..models.action_enum import check_action_enum
from ..models.source_type_enum import check_source_type_enum
from ..models.source_type_enum import SourceTypeEnum
from ..models.trigger_enum import check_trigger_enum
from ..models.trigger_enum import TriggerEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime


T = TypeVar("T", bound="GitHubIssueRule")


@_attrs_define
class GitHubIssueRule:
    """
    Attributes:
        id (UUID):
        name (str):
        source_type (SourceTypeEnum): * `any` - Any
            * `feature_request` - Feature request
            * `feedback_item` - Feedback item
            * `beta_feedback` - Beta feedback
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        order (int | Unset):
        enabled (bool | Unset):
        trigger (TriggerEnum | Unset): * `created` - Ticket created
            * `status_changed` - Ticket status changed
        trigger_status (str | Unset):
        conditions (Any | Unset):
        action (ActionEnum | Unset): * `create_issue` - Create issue
            * `skip` - Skip
        repository (None | Unset | UUID):
        labels (list[str] | Unset):
        assignees (list[str] | Unset):
    """

    id: UUID
    name: str
    source_type: SourceTypeEnum
    created_at: datetime.datetime
    updated_at: datetime.datetime
    order: int | Unset = UNSET
    enabled: bool | Unset = UNSET
    trigger: TriggerEnum | Unset = UNSET
    trigger_status: str | Unset = UNSET
    conditions: Any | Unset = UNSET
    action: ActionEnum | Unset = UNSET
    repository: None | Unset | UUID = UNSET
    labels: list[str] | Unset = UNSET
    assignees: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        source_type: str = self.source_type

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        order = self.order

        enabled = self.enabled

        trigger: str | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger

        trigger_status = self.trigger_status

        conditions = self.conditions

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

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
        field_dict.update(
            {
                "id": id,
                "name": name,
                "source_type": source_type,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if order is not UNSET:
            field_dict["order"] = order
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if trigger_status is not UNSET:
            field_dict["trigger_status"] = trigger_status
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if action is not UNSET:
            field_dict["action"] = action
        if repository is not UNSET:
            field_dict["repository"] = repository
        if labels is not UNSET:
            field_dict["labels"] = labels
        if assignees is not UNSET:
            field_dict["assignees"] = assignees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        source_type = check_source_type_enum(d.pop("source_type"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        order = d.pop("order", UNSET)

        enabled = d.pop("enabled", UNSET)

        _trigger = d.pop("trigger", UNSET)
        trigger: TriggerEnum | Unset
        if isinstance(_trigger, Unset):
            trigger = UNSET
        else:
            trigger = check_trigger_enum(_trigger)

        trigger_status = d.pop("trigger_status", UNSET)

        conditions = d.pop("conditions", UNSET)

        _action = d.pop("action", UNSET)
        action: ActionEnum | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_action_enum(_action)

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

        git_hub_issue_rule = cls(
            id=id,
            name=name,
            source_type=source_type,
            created_at=created_at,
            updated_at=updated_at,
            order=order,
            enabled=enabled,
            trigger=trigger,
            trigger_status=trigger_status,
            conditions=conditions,
            action=action,
            repository=repository,
            labels=labels,
            assignees=assignees,
        )

        git_hub_issue_rule.additional_properties = d
        return git_hub_issue_rule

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
