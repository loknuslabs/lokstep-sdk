from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.promotion_inputs import PromotionInputs


T = TypeVar("T", bound="PromoteBuildResponse")


@_attrs_define
class PromoteBuildResponse:
    """
    Attributes:
        workflow (str):
        inputs (PromotionInputs):
    """

    workflow: str
    inputs: PromotionInputs
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workflow = self.workflow

        inputs = self.inputs.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "workflow": workflow,
                "inputs": inputs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_inputs import PromotionInputs  # noqa: PLC0415

        d = dict(src_dict)
        workflow = d.pop("workflow")

        inputs = PromotionInputs.from_dict(d.pop("inputs"))

        promote_build_response = cls(
            workflow=workflow,
            inputs=inputs,
        )

        promote_build_response.additional_properties = d
        return promote_build_response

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
