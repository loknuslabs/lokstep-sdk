from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.statistics_builds_by_component import StatisticsBuildsByComponent
    from ..models.statistics_builds_by_platform import StatisticsBuildsByPlatform
    from ..models.statistics_builds_by_track import StatisticsBuildsByTrack
    from ..models.statistics_feature_requests_by_status import StatisticsFeatureRequestsByStatus
    from ..models.statistics_support_tickets_by_status import StatisticsSupportTicketsByStatus


T = TypeVar("T", bound="Statistics")


@_attrs_define
class Statistics:
    """
    Attributes:
        scope (str):
        period_start (datetime.datetime):
        period_end (datetime.datetime):
        total_users (int):
        new_users_in_period (int):
        total_builds (int):
        new_builds_in_period (int):
        builds_by_platform (StatisticsBuildsByPlatform):
        builds_by_track (StatisticsBuildsByTrack):
        builds_by_component (StatisticsBuildsByComponent):
        total_downloads (int):
        downloads_in_period (int):
        total_payments (int):
        payments_in_period (int):
        completed_payments (int):
        completed_payments_in_period (int):
        failed_payments (int):
        failed_payments_in_period (int):
        total_revenue (str):
        revenue_in_period (str):
        total_licenses (int):
        active_licenses (int):
        expired_licenses (int):
        new_licenses_in_period (int):
        total_support_tickets (int):
        support_tickets_in_period (int):
        support_tickets_by_status (StatisticsSupportTicketsByStatus):
        total_feature_requests (int):
        feature_requests_in_period (int):
        feature_requests_by_status (StatisticsFeatureRequestsByStatus):
        total_newsletters (int):
        sent_newsletters (int):
        draft_newsletters (int):
        newsletters_in_period (int):
        total_subscribers (int):
        active_subscribers (int):
        new_subscribers_in_period (int):
        total_blog_posts (int):
        published_blog_posts (int):
        draft_blog_posts (int):
        blog_posts_in_period (int):
        total_testimonials (int):
        approved_testimonials (int):
        pending_testimonials (int):
        testimonials_in_period (int):
        average_rating (float):
    """

    scope: str
    period_start: datetime.datetime
    period_end: datetime.datetime
    total_users: int
    new_users_in_period: int
    total_builds: int
    new_builds_in_period: int
    builds_by_platform: StatisticsBuildsByPlatform
    builds_by_track: StatisticsBuildsByTrack
    builds_by_component: StatisticsBuildsByComponent
    total_downloads: int
    downloads_in_period: int
    total_payments: int
    payments_in_period: int
    completed_payments: int
    completed_payments_in_period: int
    failed_payments: int
    failed_payments_in_period: int
    total_revenue: str
    revenue_in_period: str
    total_licenses: int
    active_licenses: int
    expired_licenses: int
    new_licenses_in_period: int
    total_support_tickets: int
    support_tickets_in_period: int
    support_tickets_by_status: StatisticsSupportTicketsByStatus
    total_feature_requests: int
    feature_requests_in_period: int
    feature_requests_by_status: StatisticsFeatureRequestsByStatus
    total_newsletters: int
    sent_newsletters: int
    draft_newsletters: int
    newsletters_in_period: int
    total_subscribers: int
    active_subscribers: int
    new_subscribers_in_period: int
    total_blog_posts: int
    published_blog_posts: int
    draft_blog_posts: int
    blog_posts_in_period: int
    total_testimonials: int
    approved_testimonials: int
    pending_testimonials: int
    testimonials_in_period: int
    average_rating: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.statistics_builds_by_component import StatisticsBuildsByComponent  # noqa: PLC0415
        from ..models.statistics_builds_by_platform import StatisticsBuildsByPlatform  # noqa: PLC0415
        from ..models.statistics_builds_by_track import StatisticsBuildsByTrack  # noqa: PLC0415
        from ..models.statistics_feature_requests_by_status import StatisticsFeatureRequestsByStatus  # noqa: PLC0415
        from ..models.statistics_support_tickets_by_status import StatisticsSupportTicketsByStatus  # noqa: PLC0415

        scope = self.scope

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        total_users = self.total_users

        new_users_in_period = self.new_users_in_period

        total_builds = self.total_builds

        new_builds_in_period = self.new_builds_in_period

        builds_by_platform = self.builds_by_platform.to_dict()

        builds_by_track = self.builds_by_track.to_dict()

        builds_by_component = self.builds_by_component.to_dict()

        total_downloads = self.total_downloads

        downloads_in_period = self.downloads_in_period

        total_payments = self.total_payments

        payments_in_period = self.payments_in_period

        completed_payments = self.completed_payments

        completed_payments_in_period = self.completed_payments_in_period

        failed_payments = self.failed_payments

        failed_payments_in_period = self.failed_payments_in_period

        total_revenue = self.total_revenue

        revenue_in_period = self.revenue_in_period

        total_licenses = self.total_licenses

        active_licenses = self.active_licenses

        expired_licenses = self.expired_licenses

        new_licenses_in_period = self.new_licenses_in_period

        total_support_tickets = self.total_support_tickets

        support_tickets_in_period = self.support_tickets_in_period

        support_tickets_by_status = self.support_tickets_by_status.to_dict()

        total_feature_requests = self.total_feature_requests

        feature_requests_in_period = self.feature_requests_in_period

        feature_requests_by_status = self.feature_requests_by_status.to_dict()

        total_newsletters = self.total_newsletters

        sent_newsletters = self.sent_newsletters

        draft_newsletters = self.draft_newsletters

        newsletters_in_period = self.newsletters_in_period

        total_subscribers = self.total_subscribers

        active_subscribers = self.active_subscribers

        new_subscribers_in_period = self.new_subscribers_in_period

        total_blog_posts = self.total_blog_posts

        published_blog_posts = self.published_blog_posts

        draft_blog_posts = self.draft_blog_posts

        blog_posts_in_period = self.blog_posts_in_period

        total_testimonials = self.total_testimonials

        approved_testimonials = self.approved_testimonials

        pending_testimonials = self.pending_testimonials

        testimonials_in_period = self.testimonials_in_period

        average_rating = self.average_rating

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "period_start": period_start,
                "period_end": period_end,
                "total_users": total_users,
                "new_users_in_period": new_users_in_period,
                "total_builds": total_builds,
                "new_builds_in_period": new_builds_in_period,
                "builds_by_platform": builds_by_platform,
                "builds_by_track": builds_by_track,
                "builds_by_component": builds_by_component,
                "total_downloads": total_downloads,
                "downloads_in_period": downloads_in_period,
                "total_payments": total_payments,
                "payments_in_period": payments_in_period,
                "completed_payments": completed_payments,
                "completed_payments_in_period": completed_payments_in_period,
                "failed_payments": failed_payments,
                "failed_payments_in_period": failed_payments_in_period,
                "total_revenue": total_revenue,
                "revenue_in_period": revenue_in_period,
                "total_licenses": total_licenses,
                "active_licenses": active_licenses,
                "expired_licenses": expired_licenses,
                "new_licenses_in_period": new_licenses_in_period,
                "total_support_tickets": total_support_tickets,
                "support_tickets_in_period": support_tickets_in_period,
                "support_tickets_by_status": support_tickets_by_status,
                "total_feature_requests": total_feature_requests,
                "feature_requests_in_period": feature_requests_in_period,
                "feature_requests_by_status": feature_requests_by_status,
                "total_newsletters": total_newsletters,
                "sent_newsletters": sent_newsletters,
                "draft_newsletters": draft_newsletters,
                "newsletters_in_period": newsletters_in_period,
                "total_subscribers": total_subscribers,
                "active_subscribers": active_subscribers,
                "new_subscribers_in_period": new_subscribers_in_period,
                "total_blog_posts": total_blog_posts,
                "published_blog_posts": published_blog_posts,
                "draft_blog_posts": draft_blog_posts,
                "blog_posts_in_period": blog_posts_in_period,
                "total_testimonials": total_testimonials,
                "approved_testimonials": approved_testimonials,
                "pending_testimonials": pending_testimonials,
                "testimonials_in_period": testimonials_in_period,
                "average_rating": average_rating,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.statistics_builds_by_component import StatisticsBuildsByComponent  # noqa: PLC0415
        from ..models.statistics_builds_by_platform import StatisticsBuildsByPlatform  # noqa: PLC0415
        from ..models.statistics_builds_by_track import StatisticsBuildsByTrack  # noqa: PLC0415
        from ..models.statistics_feature_requests_by_status import StatisticsFeatureRequestsByStatus  # noqa: PLC0415
        from ..models.statistics_support_tickets_by_status import StatisticsSupportTicketsByStatus  # noqa: PLC0415

        d = dict(src_dict)
        scope = d.pop("scope")

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        total_users = d.pop("total_users")

        new_users_in_period = d.pop("new_users_in_period")

        total_builds = d.pop("total_builds")

        new_builds_in_period = d.pop("new_builds_in_period")

        builds_by_platform = StatisticsBuildsByPlatform.from_dict(d.pop("builds_by_platform"))

        builds_by_track = StatisticsBuildsByTrack.from_dict(d.pop("builds_by_track"))

        builds_by_component = StatisticsBuildsByComponent.from_dict(d.pop("builds_by_component"))

        total_downloads = d.pop("total_downloads")

        downloads_in_period = d.pop("downloads_in_period")

        total_payments = d.pop("total_payments")

        payments_in_period = d.pop("payments_in_period")

        completed_payments = d.pop("completed_payments")

        completed_payments_in_period = d.pop("completed_payments_in_period")

        failed_payments = d.pop("failed_payments")

        failed_payments_in_period = d.pop("failed_payments_in_period")

        total_revenue = d.pop("total_revenue")

        revenue_in_period = d.pop("revenue_in_period")

        total_licenses = d.pop("total_licenses")

        active_licenses = d.pop("active_licenses")

        expired_licenses = d.pop("expired_licenses")

        new_licenses_in_period = d.pop("new_licenses_in_period")

        total_support_tickets = d.pop("total_support_tickets")

        support_tickets_in_period = d.pop("support_tickets_in_period")

        support_tickets_by_status = StatisticsSupportTicketsByStatus.from_dict(
            d.pop("support_tickets_by_status")
        )

        total_feature_requests = d.pop("total_feature_requests")

        feature_requests_in_period = d.pop("feature_requests_in_period")

        feature_requests_by_status = StatisticsFeatureRequestsByStatus.from_dict(
            d.pop("feature_requests_by_status")
        )

        total_newsletters = d.pop("total_newsletters")

        sent_newsletters = d.pop("sent_newsletters")

        draft_newsletters = d.pop("draft_newsletters")

        newsletters_in_period = d.pop("newsletters_in_period")

        total_subscribers = d.pop("total_subscribers")

        active_subscribers = d.pop("active_subscribers")

        new_subscribers_in_period = d.pop("new_subscribers_in_period")

        total_blog_posts = d.pop("total_blog_posts")

        published_blog_posts = d.pop("published_blog_posts")

        draft_blog_posts = d.pop("draft_blog_posts")

        blog_posts_in_period = d.pop("blog_posts_in_period")

        total_testimonials = d.pop("total_testimonials")

        approved_testimonials = d.pop("approved_testimonials")

        pending_testimonials = d.pop("pending_testimonials")

        testimonials_in_period = d.pop("testimonials_in_period")

        average_rating = d.pop("average_rating")

        statistics = cls(
            scope=scope,
            period_start=period_start,
            period_end=period_end,
            total_users=total_users,
            new_users_in_period=new_users_in_period,
            total_builds=total_builds,
            new_builds_in_period=new_builds_in_period,
            builds_by_platform=builds_by_platform,
            builds_by_track=builds_by_track,
            builds_by_component=builds_by_component,
            total_downloads=total_downloads,
            downloads_in_period=downloads_in_period,
            total_payments=total_payments,
            payments_in_period=payments_in_period,
            completed_payments=completed_payments,
            completed_payments_in_period=completed_payments_in_period,
            failed_payments=failed_payments,
            failed_payments_in_period=failed_payments_in_period,
            total_revenue=total_revenue,
            revenue_in_period=revenue_in_period,
            total_licenses=total_licenses,
            active_licenses=active_licenses,
            expired_licenses=expired_licenses,
            new_licenses_in_period=new_licenses_in_period,
            total_support_tickets=total_support_tickets,
            support_tickets_in_period=support_tickets_in_period,
            support_tickets_by_status=support_tickets_by_status,
            total_feature_requests=total_feature_requests,
            feature_requests_in_period=feature_requests_in_period,
            feature_requests_by_status=feature_requests_by_status,
            total_newsletters=total_newsletters,
            sent_newsletters=sent_newsletters,
            draft_newsletters=draft_newsletters,
            newsletters_in_period=newsletters_in_period,
            total_subscribers=total_subscribers,
            active_subscribers=active_subscribers,
            new_subscribers_in_period=new_subscribers_in_period,
            total_blog_posts=total_blog_posts,
            published_blog_posts=published_blog_posts,
            draft_blog_posts=draft_blog_posts,
            blog_posts_in_period=blog_posts_in_period,
            total_testimonials=total_testimonials,
            approved_testimonials=approved_testimonials,
            pending_testimonials=pending_testimonials,
            testimonials_in_period=testimonials_in_period,
            average_rating=average_rating,
        )

        statistics.additional_properties = d
        return statistics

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
