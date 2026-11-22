from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
    from ..models.build import Build
    from ..models.compatibility_obj import CompatibilityObj


T = TypeVar("T", bound="AdminCompatibilitySystem")


@_attrs_define
class AdminCompatibilitySystem:
    """
    Attributes:
        all_records (list[CompatibilityObj]):
        no_compatibility (list[str]):
        build_list (list[Build]):
        client_compatibility (list[CompatibilityObj] | None | Unset):
        server_compatibility (list[CompatibilityObj] | None | Unset):
    """

    all_records: list[CompatibilityObj]
    no_compatibility: list[str]
    build_list: list[Build]
    client_compatibility: list[CompatibilityObj] | None | Unset = UNSET
    server_compatibility: list[CompatibilityObj] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build import Build  # noqa: PLC0415
        from ..models.compatibility_obj import CompatibilityObj  # noqa: PLC0415

        all_records = []
        for all_records_item_data in self.all_records:
            all_records_item = all_records_item_data.to_dict()
            all_records.append(all_records_item)

        no_compatibility = self.no_compatibility

        build_list = []
        for build_list_item_data in self.build_list:
            build_list_item = build_list_item_data.to_dict()
            build_list.append(build_list_item)

        client_compatibility: list[dict[str, Any]] | None | Unset
        if isinstance(self.client_compatibility, Unset):
            client_compatibility = UNSET
        elif isinstance(self.client_compatibility, list):
            client_compatibility = []
            for client_compatibility_type_0_item_data in self.client_compatibility:
                client_compatibility_type_0_item = client_compatibility_type_0_item_data.to_dict()
                client_compatibility.append(client_compatibility_type_0_item)

        else:
            client_compatibility = self.client_compatibility

        server_compatibility: list[dict[str, Any]] | None | Unset
        if isinstance(self.server_compatibility, Unset):
            server_compatibility = UNSET
        elif isinstance(self.server_compatibility, list):
            server_compatibility = []
            for server_compatibility_type_0_item_data in self.server_compatibility:
                server_compatibility_type_0_item = server_compatibility_type_0_item_data.to_dict()
                server_compatibility.append(server_compatibility_type_0_item)

        else:
            server_compatibility = self.server_compatibility

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "all_records": all_records,
                "no_compatibility": no_compatibility,
                "build_list": build_list,
            }
        )
        if client_compatibility is not UNSET:
            field_dict["client_compatibility"] = client_compatibility
        if server_compatibility is not UNSET:
            field_dict["server_compatibility"] = server_compatibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build import Build  # noqa: PLC0415
        from ..models.compatibility_obj import CompatibilityObj  # noqa: PLC0415

        d = dict(src_dict)
        all_records = []
        _all_records = d.pop("all_records")
        for all_records_item_data in _all_records:
            all_records_item = CompatibilityObj.from_dict(all_records_item_data)

            all_records.append(all_records_item)

        no_compatibility = cast(list[str], d.pop("no_compatibility"))

        build_list = []
        _build_list = d.pop("build_list")
        for build_list_item_data in _build_list:
            build_list_item = Build.from_dict(build_list_item_data)

            build_list.append(build_list_item)

        def _parse_client_compatibility(data: object) -> list[CompatibilityObj] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                client_compatibility_type_0 = []
                _client_compatibility_type_0 = data
                for client_compatibility_type_0_item_data in _client_compatibility_type_0:
                    client_compatibility_type_0_item = CompatibilityObj.from_dict(
                        client_compatibility_type_0_item_data
                    )

                    client_compatibility_type_0.append(client_compatibility_type_0_item)

                return client_compatibility_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CompatibilityObj] | None | Unset, data)

        client_compatibility = _parse_client_compatibility(d.pop("client_compatibility", UNSET))

        def _parse_server_compatibility(data: object) -> list[CompatibilityObj] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                server_compatibility_type_0 = []
                _server_compatibility_type_0 = data
                for server_compatibility_type_0_item_data in _server_compatibility_type_0:
                    server_compatibility_type_0_item = CompatibilityObj.from_dict(
                        server_compatibility_type_0_item_data
                    )

                    server_compatibility_type_0.append(server_compatibility_type_0_item)

                return server_compatibility_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CompatibilityObj] | None | Unset, data)

        server_compatibility = _parse_server_compatibility(d.pop("server_compatibility", UNSET))

        admin_compatibility_system = cls(
            all_records=all_records,
            no_compatibility=no_compatibility,
            build_list=build_list,
            client_compatibility=client_compatibility,
            server_compatibility=server_compatibility,
        )

        admin_compatibility_system.additional_properties = d
        return admin_compatibility_system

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
