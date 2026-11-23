from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.notification_channel_create_request_config import (
        NotificationChannelCreateRequestConfig,
    )
    from ..models.notification_channel_create_request_secrets import (
        NotificationChannelCreateRequestSecrets,
    )


T = TypeVar("T", bound="NotificationChannelCreateRequest")


@_attrs_define
class NotificationChannelCreateRequest:
    """
    Attributes:
        name (str):
        provider (str | Unset):  Default: 'discord'.
        config (NotificationChannelCreateRequestConfig | Unset): Non-secret settings such as username.
        secrets (NotificationChannelCreateRequestSecrets | Unset): Write-only secrets, for Discord {'webhook_url':
            'https://discord.com/api/webhooks/...'}.
        enabled (bool | Unset):  Default: True.
    """

    name: str
    provider: str | Unset = "discord"
    config: NotificationChannelCreateRequestConfig | Unset = UNSET
    secrets: NotificationChannelCreateRequestSecrets | Unset = UNSET
    enabled: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_channel_create_request_config import (
            NotificationChannelCreateRequestConfig,
        )  # noqa: PLC0415
        from ..models.notification_channel_create_request_secrets import (
            NotificationChannelCreateRequestSecrets,
        )  # noqa: PLC0415

        name = self.name

        provider = self.provider

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        secrets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secrets, Unset):
            secrets = self.secrets.to_dict()

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if config is not UNSET:
            field_dict["config"] = config
        if secrets is not UNSET:
            field_dict["secrets"] = secrets
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        from ..models.notification_channel_create_request_config import (
            NotificationChannelCreateRequestConfig,
        )  # noqa: PLC0415
        from ..models.notification_channel_create_request_secrets import (
            NotificationChannelCreateRequestSecrets,
        )  # noqa: PLC0415

        files: types.RequestFiles = []

        files.append(("name", (None, str(self.name).encode(), "text/plain")))

        if not isinstance(self.provider, Unset):
            files.append(("provider", (None, str(self.provider).encode(), "text/plain")))

        if not isinstance(self.config, Unset):
            files.append(
                ("config", (None, json.dumps(self.config.to_dict()).encode(), "application/json"))
            )

        if not isinstance(self.secrets, Unset):
            files.append(
                ("secrets", (None, json.dumps(self.secrets.to_dict()).encode(), "application/json"))
            )

        if not isinstance(self.enabled, Unset):
            files.append(("enabled", (None, str(self.enabled).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_channel_create_request_config import (
            NotificationChannelCreateRequestConfig,
        )  # noqa: PLC0415
        from ..models.notification_channel_create_request_secrets import (
            NotificationChannelCreateRequestSecrets,
        )  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        provider = d.pop("provider", UNSET)

        _config = d.pop("config", UNSET)
        config: NotificationChannelCreateRequestConfig | Unset
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = NotificationChannelCreateRequestConfig.from_dict(_config)

        _secrets = d.pop("secrets", UNSET)
        secrets: NotificationChannelCreateRequestSecrets | Unset
        if isinstance(_secrets, Unset):
            secrets = UNSET
        else:
            secrets = NotificationChannelCreateRequestSecrets.from_dict(_secrets)

        enabled = d.pop("enabled", UNSET)

        notification_channel_create_request = cls(
            name=name,
            provider=provider,
            config=config,
            secrets=secrets,
            enabled=enabled,
        )

        notification_channel_create_request.additional_properties = d
        return notification_channel_create_request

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
