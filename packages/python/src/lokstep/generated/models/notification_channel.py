from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
    from ..models.notification_channel_config import NotificationChannelConfig
    from ..models.notification_channel_secret_hints import NotificationChannelSecretHints


T = TypeVar("T", bound="NotificationChannel")


@_attrs_define
class NotificationChannel:
    """
    Attributes:
        id (int):
        application (str): Application id.
        provider (str):
        name (str):
        config (NotificationChannelConfig):
        secret_hints (NotificationChannelSecretHints): Masked hints for stored secrets such as the webhook URL.
        enabled (bool):
        verified (bool):
        last_success_at (datetime.datetime | None):
        last_error (str):
        disabled_reason (str):
        consecutive_failures (int):
        created_at (datetime.datetime):
    """

    id: int
    application: str
    provider: str
    name: str
    config: NotificationChannelConfig
    secret_hints: NotificationChannelSecretHints
    enabled: bool
    verified: bool
    last_success_at: datetime.datetime | None
    last_error: str
    disabled_reason: str
    consecutive_failures: int
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_channel_config import NotificationChannelConfig  # noqa: PLC0415
        from ..models.notification_channel_secret_hints import NotificationChannelSecretHints  # noqa: PLC0415

        id = self.id

        application = self.application

        provider = self.provider

        name = self.name

        config = self.config.to_dict()

        secret_hints = self.secret_hints.to_dict()

        enabled = self.enabled

        verified = self.verified

        last_success_at: None | str
        if isinstance(self.last_success_at, datetime.datetime):
            last_success_at = self.last_success_at.isoformat()
        else:
            last_success_at = self.last_success_at

        last_error = self.last_error

        disabled_reason = self.disabled_reason

        consecutive_failures = self.consecutive_failures

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "application": application,
                "provider": provider,
                "name": name,
                "config": config,
                "secret_hints": secret_hints,
                "enabled": enabled,
                "verified": verified,
                "last_success_at": last_success_at,
                "last_error": last_error,
                "disabled_reason": disabled_reason,
                "consecutive_failures": consecutive_failures,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_channel_config import NotificationChannelConfig  # noqa: PLC0415
        from ..models.notification_channel_secret_hints import NotificationChannelSecretHints  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        application = d.pop("application")

        provider = d.pop("provider")

        name = d.pop("name")

        config = NotificationChannelConfig.from_dict(d.pop("config"))

        secret_hints = NotificationChannelSecretHints.from_dict(d.pop("secret_hints"))

        enabled = d.pop("enabled")

        verified = d.pop("verified")

        def _parse_last_success_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_success_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_success_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_success_at = _parse_last_success_at(d.pop("last_success_at"))

        last_error = d.pop("last_error")

        disabled_reason = d.pop("disabled_reason")

        consecutive_failures = d.pop("consecutive_failures")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        notification_channel = cls(
            id=id,
            application=application,
            provider=provider,
            name=name,
            config=config,
            secret_hints=secret_hints,
            enabled=enabled,
            verified=verified,
            last_success_at=last_success_at,
            last_error=last_error,
            disabled_reason=disabled_reason,
            consecutive_failures=consecutive_failures,
            created_at=created_at,
        )

        notification_channel.additional_properties = d
        return notification_channel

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
