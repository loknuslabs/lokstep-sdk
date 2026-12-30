from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.home_release import HomeRelease


T = TypeVar("T", bound="HomeReleases")


@_attrs_define
class HomeReleases:
    """
    Attributes:
        dev (HomeRelease | None):
        beta (HomeRelease | None):
        stable (HomeRelease | None):
    """

    dev: HomeRelease | None
    beta: HomeRelease | None
    stable: HomeRelease | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.home_release import HomeRelease  # noqa: PLC0415

        dev: dict[str, Any] | None
        if isinstance(self.dev, HomeRelease):
            dev = self.dev.to_dict()
        else:
            dev = self.dev

        beta: dict[str, Any] | None
        if isinstance(self.beta, HomeRelease):
            beta = self.beta.to_dict()
        else:
            beta = self.beta

        stable: dict[str, Any] | None
        if isinstance(self.stable, HomeRelease):
            stable = self.stable.to_dict()
        else:
            stable = self.stable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dev": dev,
                "beta": beta,
                "stable": stable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.home_release import HomeRelease  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_dev(data: object) -> HomeRelease | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dev_type_1 = HomeRelease.from_dict(data)

                return dev_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HomeRelease | None, data)

        dev = _parse_dev(d.pop("dev"))

        def _parse_beta(data: object) -> HomeRelease | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                beta_type_1 = HomeRelease.from_dict(data)

                return beta_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HomeRelease | None, data)

        beta = _parse_beta(d.pop("beta"))

        def _parse_stable(data: object) -> HomeRelease | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stable_type_1 = HomeRelease.from_dict(data)

                return stable_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HomeRelease | None, data)

        stable = _parse_stable(d.pop("stable"))

        home_releases = cls(
            dev=dev,
            beta=beta,
            stable=stable,
        )

        home_releases.additional_properties = d
        return home_releases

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
