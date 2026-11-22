from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
    from ..models.beta_feedback_analytics_by_severity import BetaFeedbackAnalyticsBySeverity
    from ..models.beta_feedback_analytics_by_status import BetaFeedbackAnalyticsByStatus
    from ..models.beta_feedback_analytics_by_type import BetaFeedbackAnalyticsByType


T = TypeVar("T", bound="BetaFeedbackAnalytics")


@_attrs_define
class BetaFeedbackAnalytics:
    """
    Attributes:
        total (int):
        by_status (BetaFeedbackAnalyticsByStatus):
        by_severity (BetaFeedbackAnalyticsBySeverity):
        by_type (BetaFeedbackAnalyticsByType):
    """

    total: int
    by_status: BetaFeedbackAnalyticsByStatus
    by_severity: BetaFeedbackAnalyticsBySeverity
    by_type: BetaFeedbackAnalyticsByType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.beta_feedback_analytics_by_severity import BetaFeedbackAnalyticsBySeverity  # noqa: PLC0415
        from ..models.beta_feedback_analytics_by_status import BetaFeedbackAnalyticsByStatus  # noqa: PLC0415
        from ..models.beta_feedback_analytics_by_type import BetaFeedbackAnalyticsByType  # noqa: PLC0415

        total = self.total

        by_status = self.by_status.to_dict()

        by_severity = self.by_severity.to_dict()

        by_type = self.by_type.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "by_status": by_status,
                "by_severity": by_severity,
                "by_type": by_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_feedback_analytics_by_severity import BetaFeedbackAnalyticsBySeverity  # noqa: PLC0415
        from ..models.beta_feedback_analytics_by_status import BetaFeedbackAnalyticsByStatus  # noqa: PLC0415
        from ..models.beta_feedback_analytics_by_type import BetaFeedbackAnalyticsByType  # noqa: PLC0415

        d = dict(src_dict)
        total = d.pop("total")

        by_status = BetaFeedbackAnalyticsByStatus.from_dict(d.pop("by_status"))

        by_severity = BetaFeedbackAnalyticsBySeverity.from_dict(d.pop("by_severity"))

        by_type = BetaFeedbackAnalyticsByType.from_dict(d.pop("by_type"))

        beta_feedback_analytics = cls(
            total=total,
            by_status=by_status,
            by_severity=by_severity,
            by_type=by_type,
        )

        beta_feedback_analytics.additional_properties = d
        return beta_feedback_analytics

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
