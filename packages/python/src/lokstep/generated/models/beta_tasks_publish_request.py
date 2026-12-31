from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="BetaTasksPublishRequest")


@_attrs_define
class BetaTasksPublishRequest:
    """Either a list or everything, never both and never neither.

    Attributes:
        app (UUID):
        tasks (list[UUID] | Unset): The tasks to publish, at most 500.
        all_drafts (bool | Unset): Every draft of the app instead of a list.
    """

    app: UUID
    tasks: list[UUID] | Unset = UNSET
    all_drafts: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        tasks: list[str] | Unset = UNSET
        if not isinstance(self.tasks, Unset):
            tasks = []
            for tasks_item_data in self.tasks:
                tasks_item = str(tasks_item_data)
                tasks.append(tasks_item)

        all_drafts = self.all_drafts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
            }
        )
        if tasks is not UNSET:
            field_dict["tasks"] = tasks
        if all_drafts is not UNSET:
            field_dict["all_drafts"] = all_drafts

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.tasks, Unset):
            for tasks_item_element in self.tasks:
                files.append(("tasks", (None, str(tasks_item_element), "text/plain")))

        if not isinstance(self.all_drafts, Unset):
            files.append(("all_drafts", (None, str(self.all_drafts).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app = UUID(d.pop("app"))

        _tasks = d.pop("tasks", UNSET)
        tasks: list[UUID] | Unset = UNSET
        if _tasks is not UNSET:
            tasks = []
            for tasks_item_data in _tasks:
                tasks_item = UUID(tasks_item_data)

                tasks.append(tasks_item)

        all_drafts = d.pop("all_drafts", UNSET)

        beta_tasks_publish_request = cls(
            app=app,
            tasks=tasks,
            all_drafts=all_drafts,
        )

        beta_tasks_publish_request.additional_properties = d
        return beta_tasks_publish_request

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
