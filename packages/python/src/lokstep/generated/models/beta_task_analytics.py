from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.beta_task_analytics_by_status import BetaTaskAnalyticsByStatus


T = TypeVar("T", bound="BetaTaskAnalytics")


@_attrs_define
class BetaTaskAnalytics:
    """
    Attributes:
        tasks_created (int):
        tasks_assigned (int):
        tasks_completed (int):
        task_completion_rate (float):
        by_status (BetaTaskAnalyticsByStatus):
    """

    tasks_created: int
    tasks_assigned: int
    tasks_completed: int
    task_completion_rate: float
    by_status: BetaTaskAnalyticsByStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beta_task_analytics_by_status import BetaTaskAnalyticsByStatus  # noqa: PLC0415

        tasks_created = self.tasks_created

        tasks_assigned = self.tasks_assigned

        tasks_completed = self.tasks_completed

        task_completion_rate = self.task_completion_rate

        by_status = self.by_status.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tasks_created": tasks_created,
                "tasks_assigned": tasks_assigned,
                "tasks_completed": tasks_completed,
                "task_completion_rate": task_completion_rate,
                "by_status": by_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_task_analytics_by_status import BetaTaskAnalyticsByStatus  # noqa: PLC0415

        d = dict(src_dict)
        tasks_created = d.pop("tasks_created")

        tasks_assigned = d.pop("tasks_assigned")

        tasks_completed = d.pop("tasks_completed")

        task_completion_rate = d.pop("task_completion_rate")

        by_status = BetaTaskAnalyticsByStatus.from_dict(d.pop("by_status"))

        beta_task_analytics = cls(
            tasks_created=tasks_created,
            tasks_assigned=tasks_assigned,
            tasks_completed=tasks_completed,
            task_completion_rate=task_completion_rate,
            by_status=by_status,
        )

        beta_task_analytics.additional_properties = d
        return beta_task_analytics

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
