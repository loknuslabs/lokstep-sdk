from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewsletterList")


@_attrs_define
class NewsletterList:
    """
    Attributes:
        id (UUID):
        app (UUID):
        title (str):
        subtitle (str):
        created (datetime.datetime):
        updated (datetime.datetime):
        draft (bool | Unset):
        sent (bool | Unset):
        sent_at (datetime.datetime | None | Unset):
    """

    id: UUID
    app: UUID
    title: str
    subtitle: str
    created: datetime.datetime
    updated: datetime.datetime
    draft: bool | Unset = UNSET
    sent: bool | Unset = UNSET
    sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        app = str(self.app)

        title = self.title

        subtitle = self.subtitle

        created = self.created.isoformat()

        updated = self.updated.isoformat()

        draft = self.draft

        sent = self.sent

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "app": app,
                "title": title,
                "subtitle": subtitle,
                "created": created,
                "updated": updated,
            }
        )
        if draft is not UNSET:
            field_dict["draft"] = draft
        if sent is not UNSET:
            field_dict["sent"] = sent
        if sent_at is not UNSET:
            field_dict["sent_at"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        app = UUID(d.pop("app"))

        title = d.pop("title")

        subtitle = d.pop("subtitle")

        created = datetime.datetime.fromisoformat(d.pop("created"))

        updated = datetime.datetime.fromisoformat(d.pop("updated"))

        draft = d.pop("draft", UNSET)

        sent = d.pop("sent", UNSET)

        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sent_at", UNSET))

        newsletter_list = cls(
            id=id,
            app=app,
            title=title,
            subtitle=subtitle,
            created=created,
            updated=updated,
            draft=draft,
            sent=sent,
            sent_at=sent_at,
        )

        newsletter_list.additional_properties = d
        return newsletter_list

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
