from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.priority_1_af_enum import check_priority_1_af_enum
from ..models.priority_1_af_enum import Priority1AfEnum
from ..models.priority_e88_enum import check_priority_e88_enum
from ..models.priority_e88_enum import PriorityE88Enum
from ..models.status_f65_enum import check_status_f65_enum
from ..models.status_f65_enum import StatusF65Enum
from ..types import UNSET, Unset
from typing import cast


T = TypeVar("T", bound="BetaFeedbackStatusRequest")


@_attrs_define
class BetaFeedbackStatusRequest:
    """
    Attributes:
        status (StatusF65Enum): * `submitted` - Submitted
            * `reviewing` - Reviewing
            * `accepted` - Accepted
            * `rejected` - Rejected
            * `in_progress` - In Progress
            * `resolved` - Resolved
            * `closed` - Closed
        priority (Priority1AfEnum | Unset): * `low` - Low
            * `normal` - Normal
            * `high` - High
            * `urgent` - Urgent
        severity (PriorityE88Enum | Unset): * `low` - Low
            * `medium` - Medium
            * `high` - High
            * `critical` - Critical
    """

    status: StatusF65Enum
    priority: Priority1AfEnum | Unset = UNSET
    severity: PriorityE88Enum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if priority is not UNSET:
            field_dict["priority"] = priority
        if severity is not UNSET:
            field_dict["severity"] = severity

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("status", (None, str(self.status).encode(), "text/plain")))

        if not isinstance(self.priority, Unset):
            files.append(("priority", (None, str(self.priority).encode(), "text/plain")))

        if not isinstance(self.severity, Unset):
            files.append(("severity", (None, str(self.severity).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_status_f65_enum(d.pop("status"))

        _priority = d.pop("priority", UNSET)
        priority: Priority1AfEnum | Unset
        if isinstance(_priority, Unset):
            priority = UNSET
        else:
            priority = check_priority_1_af_enum(_priority)

        _severity = d.pop("severity", UNSET)
        severity: PriorityE88Enum | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = check_priority_e88_enum(_severity)

        beta_feedback_status_request = cls(
            status=status,
            priority=priority,
            severity=severity,
        )

        beta_feedback_status_request.additional_properties = d
        return beta_feedback_status_request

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
