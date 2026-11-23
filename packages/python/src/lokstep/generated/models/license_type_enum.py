from typing import Literal

LicenseTypeEnum = Literal["beta", "complimentary", "development", "paid", "trial"]

LICENSE_TYPE_ENUM_VALUES: set[LicenseTypeEnum] = {
    "beta",
    "complimentary",
    "development",
    "paid",
    "trial",
}


def check_license_type_enum(value: str) -> LicenseTypeEnum:
    if value in LICENSE_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LICENSE_TYPE_ENUM_VALUES!r}")
