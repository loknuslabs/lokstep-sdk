from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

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


T = TypeVar("T", bound="PatchedGitHubIssueRuleRequest")


@_attrs_define
class PatchedGitHubIssueRuleRequest:
    """
    Attributes:
        name (str | Unset):
        order (int | Unset):
        enabled (bool | Unset):
        trigger (TriggerEnum | Unset): * `created` - Ticket created
            * `status_changed` - Ticket status changed
        trigger_status (str | Unset):
        source_type (SourceTypeEnum | Unset): * `any` - Any
            * `feature_request` - Feature request
            * `feedback_item` - Feedback item
            * `beta_feedback` - Beta feedback
        conditions (Any | Unset):
        action (ActionEnum | Unset): * `create_issue` - Create issue
            * `skip` - Skip
        repository (None | Unset | UUID):
        labels (list[str] | Unset):
        assignees (list[str] | Unset):
    """

    name: str | Unset = UNSET
    order: int | Unset = UNSET
    enabled: bool | Unset = UNSET
    trigger: TriggerEnum | Unset = UNSET
    trigger_status: str | Unset = UNSET
    source_type: SourceTypeEnum | Unset = UNSET
    conditions: Any | Unset = UNSET
    action: ActionEnum | Unset = UNSET
    repository: None | Unset | UUID = UNSET
    labels: list[str] | Unset = UNSET
    assignees: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        order = self.order

        enabled = self.enabled

        trigger: str | Unset = UNSET
        if not isinstance(self.trigger, Unset):
            trigger = self.trigger

        trigger_status = self.trigger_status

        source_type: str | Unset = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type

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
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if trigger_status is not UNSET:
            field_dict["trigger_status"] = trigger_status
        if source_type is not UNSET:
            field_dict["source_type"] = source_type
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

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.name, Unset):
            files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.order, Unset):
            files.append(("order", (None, str(self.order).encode(), "text/plain")))

        if not isinstance(self.enabled, Unset):
            files.append(("enabled", (None, str(self.enabled).encode(), "text/plain")))

        if not isinstance(self.trigger, Unset):
            files.append(("trigger", (None, str(self.trigger).encode(), "text/plain")))

        if not isinstance(self.trigger_status, Unset):
            files.append(
                ("trigger_status", (None, str(self.trigger_status).encode(), "text/plain"))
            )

        if not isinstance(self.source_type, Unset):
            files.append(("source_type", (None, str(self.source_type).encode(), "text/plain")))

        if not isinstance(self.conditions, Unset):
            files.append(("conditions", (None, str(self.conditions).encode(), "text/plain")))

        if not isinstance(self.action, Unset):
            files.append(("action", (None, str(self.action).encode(), "text/plain")))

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
        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        enabled = d.pop("enabled", UNSET)

        _trigger = d.pop("trigger", UNSET)
        trigger: TriggerEnum | Unset
        if isinstance(_trigger, Unset):
            trigger = UNSET
        else:
            trigger = check_trigger_enum(_trigger)

        trigger_status = d.pop("trigger_status", UNSET)

        _source_type = d.pop("source_type", UNSET)
        source_type: SourceTypeEnum | Unset
        if isinstance(_source_type, Unset):
            source_type = UNSET
        else:
            source_type = check_source_type_enum(_source_type)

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

        patched_git_hub_issue_rule_request = cls(
            name=name,
            order=order,
            enabled=enabled,
            trigger=trigger,
            trigger_status=trigger_status,
            source_type=source_type,
            conditions=conditions,
            action=action,
            repository=repository,
            labels=labels,
            assignees=assignees,
        )

        patched_git_hub_issue_rule_request.additional_properties = d
        return patched_git_hub_issue_rule_request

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
