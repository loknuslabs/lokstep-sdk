from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, Unset

T = TypeVar("T", bound="BetaTasksAssignRequest")


@_attrs_define
class BetaTasksAssignRequest:
    """Either a list or everything, never both and never neither.

    Attributes:
        app (UUID):
        tasks (list[UUID] | Unset): The tasks to assign, at most 500.
        all_published (bool | Unset): Every published task of the app instead of a list.
        testers (list[UUID] | Unset): The testers who get them, at most 500.
        all_testers (bool | Unset): Everyone who tests, each in their own program. People who join later get the tasks
            too.
    """

    app: UUID
    tasks: list[UUID] | Unset = UNSET
    all_published: bool | Unset = UNSET
    testers: list[UUID] | Unset = UNSET
    all_testers: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app = str(self.app)

        tasks: list[str] | Unset = UNSET
        if not isinstance(self.tasks, Unset):
            tasks = []
            for tasks_item_data in self.tasks:
                tasks_item = str(tasks_item_data)
                tasks.append(tasks_item)

        all_published = self.all_published

        testers: list[str] | Unset = UNSET
        if not isinstance(self.testers, Unset):
            testers = []
            for testers_item_data in self.testers:
                testers_item = str(testers_item_data)
                testers.append(testers_item)

        all_testers = self.all_testers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app": app,
            }
        )
        if tasks is not UNSET:
            field_dict["tasks"] = tasks
        if all_published is not UNSET:
            field_dict["all_published"] = all_published
        if testers is not UNSET:
            field_dict["testers"] = testers
        if all_testers is not UNSET:
            field_dict["all_testers"] = all_testers

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("app", (None, str(self.app), "text/plain")))

        if not isinstance(self.tasks, Unset):
            for tasks_item_element in self.tasks:
                files.append(("tasks", (None, str(tasks_item_element), "text/plain")))

        if not isinstance(self.all_published, Unset):
            files.append(("all_published", (None, str(self.all_published).encode(), "text/plain")))

        if not isinstance(self.testers, Unset):
            for testers_item_element in self.testers:
                files.append(("testers", (None, str(testers_item_element), "text/plain")))

        if not isinstance(self.all_testers, Unset):
            files.append(("all_testers", (None, str(self.all_testers).encode(), "text/plain")))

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

        all_published = d.pop("all_published", UNSET)

        _testers = d.pop("testers", UNSET)
        testers: list[UUID] | Unset = UNSET
        if _testers is not UNSET:
            testers = []
            for testers_item_data in _testers:
                testers_item = UUID(testers_item_data)

                testers.append(testers_item)

        all_testers = d.pop("all_testers", UNSET)

        beta_tasks_assign_request = cls(
            app=app,
            tasks=tasks,
            all_published=all_published,
            testers=testers,
            all_testers=all_testers,
        )

        beta_tasks_assign_request.additional_properties = d
        return beta_tasks_assign_request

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
