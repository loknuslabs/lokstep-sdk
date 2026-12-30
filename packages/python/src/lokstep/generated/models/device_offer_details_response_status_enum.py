from typing import Literal

DeviceOfferDetailsResponseStatusEnum = Literal[
    "approved", "claimed", "collected", "denied", "expired", "offered"
]

DEVICE_OFFER_DETAILS_RESPONSE_STATUS_ENUM_VALUES: set[DeviceOfferDetailsResponseStatusEnum] = {
    "approved",
    "claimed",
    "collected",
    "denied",
    "expired",
    "offered",
}


def check_device_offer_details_response_status_enum(
    value: str,
) -> DeviceOfferDetailsResponseStatusEnum:
    if value in DEVICE_OFFER_DETAILS_RESPONSE_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DEVICE_OFFER_DETAILS_RESPONSE_STATUS_ENUM_VALUES!r}"
    )
