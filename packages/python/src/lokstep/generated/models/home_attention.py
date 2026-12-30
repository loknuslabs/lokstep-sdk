from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.home_attention_kind_enum import HomeAttentionKindEnum, check_home_attention_kind_enum

if TYPE_CHECKING:
    from ..models.home_app_reference import HomeAppReference


T = TypeVar("T", bound="HomeAttention")


@_attrs_define
class HomeAttention:
    """
    Attributes:
        kind (HomeAttentionKindEnum): * `payments_failed` - payments_failed
            * `beta_feedback_new` - beta_feedback_new
            * `tickets_open` - tickets_open
            * `feedback_open` - feedback_open
            * `feature_requests_open` - feature_requests_open
            * `beta_invitations_expiring` - beta_invitations_expiring
            * `my_tasks` - my_tasks
            * `my_licenses_need_terms` - my_licenses_need_terms
            * `my_invitations` - my_invitations
        count (int):
        latest_at (datetime.datetime): When the newest one arrived. For expiring invitations, when the last of them
            expires.
        app (HomeAppReference | None):
    """

    kind: HomeAttentionKindEnum
    count: int
    latest_at: datetime.datetime
    app: HomeAppReference | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.home_app_reference import HomeAppReference  # noqa: PLC0415

        kind: str = self.kind

        count = self.count

        latest_at = self.latest_at.isoformat()

        app: dict[str, Any] | None
        if isinstance(self.app, HomeAppReference):
            app = self.app.to_dict()
        else:
            app = self.app

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "count": count,
                "latest_at": latest_at,
                "app": app,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.home_app_reference import HomeAppReference  # noqa: PLC0415

        d = dict(src_dict)
        kind = check_home_attention_kind_enum(d.pop("kind"))

        count = d.pop("count")

        latest_at = datetime.datetime.fromisoformat(d.pop("latest_at"))

        def _parse_app(data: object) -> HomeAppReference | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                app_type_1 = HomeAppReference.from_dict(data)

                return app_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HomeAppReference | None, data)

        app = _parse_app(d.pop("app"))

        home_attention = cls(
            kind=kind,
            count=count,
            latest_at=latest_at,
            app=app,
        )

        home_attention.additional_properties = d
        return home_attention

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
