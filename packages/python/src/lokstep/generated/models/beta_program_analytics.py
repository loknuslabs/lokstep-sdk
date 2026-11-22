from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.beta_program_analytics_activity_over_time_item import (
        BetaProgramAnalyticsActivityOverTimeItem,
    )
    from ..models.beta_program_analytics_feedback_by_build_item import (
        BetaProgramAnalyticsFeedbackByBuildItem,
    )
    from ..models.beta_program_analytics_feedback_by_severity import (
        BetaProgramAnalyticsFeedbackBySeverity,
    )
    from ..models.beta_program_analytics_feedback_by_status import (
        BetaProgramAnalyticsFeedbackByStatus,
    )
    from ..models.beta_program_analytics_feedback_by_type import BetaProgramAnalyticsFeedbackByType
    from ..models.beta_program_analytics_feedback_over_time_item import (
        BetaProgramAnalyticsFeedbackOverTimeItem,
    )


T = TypeVar("T", bound="BetaProgramAnalytics")


@_attrs_define
class BetaProgramAnalytics:
    """
    Attributes:
        program_id (str):
        invited_testers (int):
        active_testers (int):
        inactive_testers (int):
        removed_testers (int):
        invitation_total (int):
        accepted_invitations (int):
        invitation_acceptance_rate (float):
        feedback_submissions (int):
        bug_reports (int):
        feature_requests (int):
        feedback_by_status (BetaProgramAnalyticsFeedbackByStatus):
        feedback_by_severity (BetaProgramAnalyticsFeedbackBySeverity):
        feedback_by_type (BetaProgramAnalyticsFeedbackByType):
        feedback_by_build (list[BetaProgramAnalyticsFeedbackByBuildItem]):
        tasks_created (int):
        tasks_assigned (int):
        tasks_completed (int):
        task_completion_rate (float):
        activity_count (int):
        activity_over_time (list[BetaProgramAnalyticsActivityOverTimeItem]):
        feedback_over_time (list[BetaProgramAnalyticsFeedbackOverTimeItem]):
    """

    program_id: str
    invited_testers: int
    active_testers: int
    inactive_testers: int
    removed_testers: int
    invitation_total: int
    accepted_invitations: int
    invitation_acceptance_rate: float
    feedback_submissions: int
    bug_reports: int
    feature_requests: int
    feedback_by_status: BetaProgramAnalyticsFeedbackByStatus
    feedback_by_severity: BetaProgramAnalyticsFeedbackBySeverity
    feedback_by_type: BetaProgramAnalyticsFeedbackByType
    feedback_by_build: list[BetaProgramAnalyticsFeedbackByBuildItem]
    tasks_created: int
    tasks_assigned: int
    tasks_completed: int
    task_completion_rate: float
    activity_count: int
    activity_over_time: list[BetaProgramAnalyticsActivityOverTimeItem]
    feedback_over_time: list[BetaProgramAnalyticsFeedbackOverTimeItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beta_program_analytics_activity_over_time_item import (
            BetaProgramAnalyticsActivityOverTimeItem,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_build_item import (
            BetaProgramAnalyticsFeedbackByBuildItem,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_severity import (
            BetaProgramAnalyticsFeedbackBySeverity,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_status import (
            BetaProgramAnalyticsFeedbackByStatus,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_type import (
            BetaProgramAnalyticsFeedbackByType,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_over_time_item import (
            BetaProgramAnalyticsFeedbackOverTimeItem,
        )  # noqa: PLC0415

        program_id = self.program_id

        invited_testers = self.invited_testers

        active_testers = self.active_testers

        inactive_testers = self.inactive_testers

        removed_testers = self.removed_testers

        invitation_total = self.invitation_total

        accepted_invitations = self.accepted_invitations

        invitation_acceptance_rate = self.invitation_acceptance_rate

        feedback_submissions = self.feedback_submissions

        bug_reports = self.bug_reports

        feature_requests = self.feature_requests

        feedback_by_status = self.feedback_by_status.to_dict()

        feedback_by_severity = self.feedback_by_severity.to_dict()

        feedback_by_type = self.feedback_by_type.to_dict()

        feedback_by_build = []
        for feedback_by_build_item_data in self.feedback_by_build:
            feedback_by_build_item = feedback_by_build_item_data.to_dict()
            feedback_by_build.append(feedback_by_build_item)

        tasks_created = self.tasks_created

        tasks_assigned = self.tasks_assigned

        tasks_completed = self.tasks_completed

        task_completion_rate = self.task_completion_rate

        activity_count = self.activity_count

        activity_over_time = []
        for activity_over_time_item_data in self.activity_over_time:
            activity_over_time_item = activity_over_time_item_data.to_dict()
            activity_over_time.append(activity_over_time_item)

        feedback_over_time = []
        for feedback_over_time_item_data in self.feedback_over_time:
            feedback_over_time_item = feedback_over_time_item_data.to_dict()
            feedback_over_time.append(feedback_over_time_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "program_id": program_id,
                "invited_testers": invited_testers,
                "active_testers": active_testers,
                "inactive_testers": inactive_testers,
                "removed_testers": removed_testers,
                "invitation_total": invitation_total,
                "accepted_invitations": accepted_invitations,
                "invitation_acceptance_rate": invitation_acceptance_rate,
                "feedback_submissions": feedback_submissions,
                "bug_reports": bug_reports,
                "feature_requests": feature_requests,
                "feedback_by_status": feedback_by_status,
                "feedback_by_severity": feedback_by_severity,
                "feedback_by_type": feedback_by_type,
                "feedback_by_build": feedback_by_build,
                "tasks_created": tasks_created,
                "tasks_assigned": tasks_assigned,
                "tasks_completed": tasks_completed,
                "task_completion_rate": task_completion_rate,
                "activity_count": activity_count,
                "activity_over_time": activity_over_time,
                "feedback_over_time": feedback_over_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_program_analytics_activity_over_time_item import (
            BetaProgramAnalyticsActivityOverTimeItem,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_build_item import (
            BetaProgramAnalyticsFeedbackByBuildItem,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_severity import (
            BetaProgramAnalyticsFeedbackBySeverity,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_status import (
            BetaProgramAnalyticsFeedbackByStatus,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_by_type import (
            BetaProgramAnalyticsFeedbackByType,
        )  # noqa: PLC0415
        from ..models.beta_program_analytics_feedback_over_time_item import (
            BetaProgramAnalyticsFeedbackOverTimeItem,
        )  # noqa: PLC0415

        d = dict(src_dict)
        program_id = d.pop("program_id")

        invited_testers = d.pop("invited_testers")

        active_testers = d.pop("active_testers")

        inactive_testers = d.pop("inactive_testers")

        removed_testers = d.pop("removed_testers")

        invitation_total = d.pop("invitation_total")

        accepted_invitations = d.pop("accepted_invitations")

        invitation_acceptance_rate = d.pop("invitation_acceptance_rate")

        feedback_submissions = d.pop("feedback_submissions")

        bug_reports = d.pop("bug_reports")

        feature_requests = d.pop("feature_requests")

        feedback_by_status = BetaProgramAnalyticsFeedbackByStatus.from_dict(
            d.pop("feedback_by_status")
        )

        feedback_by_severity = BetaProgramAnalyticsFeedbackBySeverity.from_dict(
            d.pop("feedback_by_severity")
        )

        feedback_by_type = BetaProgramAnalyticsFeedbackByType.from_dict(d.pop("feedback_by_type"))

        feedback_by_build = []
        _feedback_by_build = d.pop("feedback_by_build")
        for feedback_by_build_item_data in _feedback_by_build:
            feedback_by_build_item = BetaProgramAnalyticsFeedbackByBuildItem.from_dict(
                feedback_by_build_item_data
            )

            feedback_by_build.append(feedback_by_build_item)

        tasks_created = d.pop("tasks_created")

        tasks_assigned = d.pop("tasks_assigned")

        tasks_completed = d.pop("tasks_completed")

        task_completion_rate = d.pop("task_completion_rate")

        activity_count = d.pop("activity_count")

        activity_over_time = []
        _activity_over_time = d.pop("activity_over_time")
        for activity_over_time_item_data in _activity_over_time:
            activity_over_time_item = BetaProgramAnalyticsActivityOverTimeItem.from_dict(
                activity_over_time_item_data
            )

            activity_over_time.append(activity_over_time_item)

        feedback_over_time = []
        _feedback_over_time = d.pop("feedback_over_time")
        for feedback_over_time_item_data in _feedback_over_time:
            feedback_over_time_item = BetaProgramAnalyticsFeedbackOverTimeItem.from_dict(
                feedback_over_time_item_data
            )

            feedback_over_time.append(feedback_over_time_item)

        beta_program_analytics = cls(
            program_id=program_id,
            invited_testers=invited_testers,
            active_testers=active_testers,
            inactive_testers=inactive_testers,
            removed_testers=removed_testers,
            invitation_total=invitation_total,
            accepted_invitations=accepted_invitations,
            invitation_acceptance_rate=invitation_acceptance_rate,
            feedback_submissions=feedback_submissions,
            bug_reports=bug_reports,
            feature_requests=feature_requests,
            feedback_by_status=feedback_by_status,
            feedback_by_severity=feedback_by_severity,
            feedback_by_type=feedback_by_type,
            feedback_by_build=feedback_by_build,
            tasks_created=tasks_created,
            tasks_assigned=tasks_assigned,
            tasks_completed=tasks_completed,
            task_completion_rate=task_completion_rate,
            activity_count=activity_count,
            activity_over_time=activity_over_time,
            feedback_over_time=feedback_over_time,
        )

        beta_program_analytics.additional_properties = d
        return beta_program_analytics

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
