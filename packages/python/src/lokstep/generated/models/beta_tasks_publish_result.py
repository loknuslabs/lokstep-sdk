from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.beta_tasks_skipped import BetaTasksSkipped


T = TypeVar("T", bound="BetaTasksPublishResult")


@_attrs_define
class BetaTasksPublishResult:
    """
    Attributes:
        assigned (int): Assignments that were made.
        skipped (int):
        reasons (list[BetaTasksSkipped]):
        email_problem (str): Why testers got no email. Empty when nothing went wrong.
        published (int):
    """

    assigned: int
    skipped: int
    reasons: list[BetaTasksSkipped]
    email_problem: str
    published: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assigned = self.assigned

        skipped = self.skipped

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item = reasons_item_data.to_dict()
            reasons.append(reasons_item)

        email_problem = self.email_problem

        published = self.published

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assigned": assigned,
                "skipped": skipped,
                "reasons": reasons,
                "email_problem": email_problem,
                "published": published,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_tasks_skipped import BetaTasksSkipped  # noqa: PLC0415

        d = dict(src_dict)
        assigned = d.pop("assigned")

        skipped = d.pop("skipped")

        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in _reasons:
            reasons_item = BetaTasksSkipped.from_dict(reasons_item_data)

            reasons.append(reasons_item)

        email_problem = d.pop("email_problem")

        published = d.pop("published")

        beta_tasks_publish_result = cls(
            assigned=assigned,
            skipped=skipped,
            reasons=reasons,
            email_problem=email_problem,
            published=published,
        )

        beta_tasks_publish_result.additional_properties = d
        return beta_tasks_publish_result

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
