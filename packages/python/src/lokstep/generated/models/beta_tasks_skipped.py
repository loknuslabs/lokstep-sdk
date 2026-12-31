from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.beta_task_skipped_enum import BetaTaskSkippedEnum, check_beta_task_skipped_enum

T = TypeVar("T", bound="BetaTasksSkipped")


@_attrs_define
class BetaTasksSkipped:
    """
    Attributes:
        code (BetaTaskSkippedEnum): * `task_not_found` - Tasks that aren't in this app
            * `task_draft` - Tasks that are still drafts
            * `task_closed` - Tasks that are closed or archived
            * `task_published` - Tasks that were published already
            * `task_program` - Tasks of a program that isn't running or takes no tasks
            * `tester_not_found` - Testers who aren't in this app's programs
            * `tester_not_active` - Testers who haven't joined yet, or no longer test
            * `not_in_program` - Assignments of a task to someone who isn't in its program
            * `already_assigned` - Assignments that were there already
        count (int):
    """

    code: BetaTaskSkippedEnum
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code: str = self.code

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = check_beta_task_skipped_enum(d.pop("code"))

        count = d.pop("count")

        beta_tasks_skipped = cls(
            code=code,
            count=count,
        )

        beta_tasks_skipped.additional_properties = d
        return beta_tasks_skipped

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
