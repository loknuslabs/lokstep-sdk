from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.runtime_release import RuntimeRelease


T = TypeVar("T", bound="RuntimeReleaseNotesResponse")


@_attrs_define
class RuntimeReleaseNotesResponse:
    """
    Attributes:
        current (RuntimeRelease):
        newer (list[RuntimeRelease]):
    """

    current: RuntimeRelease
    newer: list[RuntimeRelease]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current = self.current.to_dict()

        newer = []
        for newer_item_data in self.newer:
            newer_item = newer_item_data.to_dict()
            newer.append(newer_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "current": current,
                "newer": newer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_release import RuntimeRelease  # noqa: PLC0415

        d = dict(src_dict)
        current = RuntimeRelease.from_dict(d.pop("current"))

        newer = []
        _newer = d.pop("newer")
        for newer_item_data in _newer:
            newer_item = RuntimeRelease.from_dict(newer_item_data)

            newer.append(newer_item)

        runtime_release_notes_response = cls(
            current=current,
            newer=newer,
        )

        runtime_release_notes_response.additional_properties = d
        return runtime_release_notes_response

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
