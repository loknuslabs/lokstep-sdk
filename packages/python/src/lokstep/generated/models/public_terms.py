from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.terms_version import TermsVersion


T = TypeVar("T", bound="PublicTerms")


@_attrs_define
class PublicTerms:
    """
    Attributes:
        current (None | TermsVersion): Null until the first version is published.
    """

    current: None | TermsVersion
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.terms_version import TermsVersion  # noqa: PLC0415

        current: dict[str, Any] | None
        if isinstance(self.current, TermsVersion):
            current = self.current.to_dict()
        else:
            current = self.current

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current": current,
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

        public_terms = cls(
            current=current,
        )

        public_terms.additional_properties = d
        return public_terms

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
