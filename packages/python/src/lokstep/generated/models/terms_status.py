from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.terms_version import TermsVersion


T = TypeVar("T", bound="TermsStatus")


@_attrs_define
class TermsStatus:
    """
    Attributes:
        current (None | TermsVersion): The next text to accept, or the newest one when nothing is left. Null until it is
            published.
        accepted (bool): Whether everything is accepted, so that new licenses work.
        accepted_before (bool): Whether this person ever accepted an earlier or current version of the text in
            `current`.
        held_licenses (int): Licenses that wait for this person to accept.
    """

    current: None | TermsVersion
    accepted: bool
    accepted_before: bool
    held_licenses: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.terms_version import TermsVersion  # noqa: PLC0415

        current: dict[str, Any] | None
        if isinstance(self.current, TermsVersion):
            current = self.current.to_dict()
        else:
            current = self.current

        accepted = self.accepted

        accepted_before = self.accepted_before

        held_licenses = self.held_licenses

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current": current,
                "accepted": accepted,
                "accepted_before": accepted_before,
                "held_licenses": held_licenses,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.terms_version import TermsVersion  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_current(data: object) -> None | TermsVersion:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_type_1 = TermsVersion.from_dict(data)

                return current_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TermsVersion, data)

        current = _parse_current(d.pop("current"))

        accepted = d.pop("accepted")

        accepted_before = d.pop("accepted_before")

        held_licenses = d.pop("held_licenses")

        terms_status = cls(
            current=current,
            accepted=accepted,
            accepted_before=accepted_before,
            held_licenses=held_licenses,
        )

        terms_status.additional_properties = d
        return terms_status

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
