from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


T = TypeVar("T", bound="BetaAnalyticsOverview")


@_attrs_define
class BetaAnalyticsOverview:
    """
    Attributes:
        programs (int):
        active_programs (int):
        active_testers (int):
        feedback_submissions (int):
        bug_reports (int):
        open_feedback (int):
    """

    programs: int
    active_programs: int
    active_testers: int
    feedback_submissions: int
    bug_reports: int
    open_feedback: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        programs = self.programs

        active_programs = self.active_programs

        active_testers = self.active_testers

        feedback_submissions = self.feedback_submissions

        bug_reports = self.bug_reports

        open_feedback = self.open_feedback

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "programs": programs,
                "active_programs": active_programs,
                "active_testers": active_testers,
                "feedback_submissions": feedback_submissions,
                "bug_reports": bug_reports,
                "open_feedback": open_feedback,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        programs = d.pop("programs")

        active_programs = d.pop("active_programs")

        active_testers = d.pop("active_testers")

        feedback_submissions = d.pop("feedback_submissions")

        bug_reports = d.pop("bug_reports")

        open_feedback = d.pop("open_feedback")

        beta_analytics_overview = cls(
            programs=programs,
            active_programs=active_programs,
            active_testers=active_testers,
            feedback_submissions=feedback_submissions,
            bug_reports=bug_reports,
            open_feedback=open_feedback,
        )

        beta_analytics_overview.additional_properties = d
        return beta_analytics_overview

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
