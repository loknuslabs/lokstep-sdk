from typing import Literal

DeploymentTypeEnum = Literal["app_store", "local", "self_hosted"]

DEPLOYMENT_TYPE_ENUM_VALUES: set[DeploymentTypeEnum] = {
    "app_store",
    "local",
    "self_hosted",
}


def check_deployment_type_enum(value: str) -> DeploymentTypeEnum:
    if value in DEPLOYMENT_TYPE_ENUM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DEPLOYMENT_TYPE_ENUM_VALUES!r}")
