from typing import Literal

RuntimeReportKindEnum = Literal["feature_request", "problem", "review"]

RUNTIME_REPORT_KIND_ENUM_VALUES: set[RuntimeReportKindEnum] = {
    "feature_request",
    "problem",
    "review",
}


def check_runtime_report_kind_enum(value: str) -> RuntimeReportKindEnum:
    if value in RUNTIME_REPORT_KIND_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RUNTIME_REPORT_KIND_ENUM_VALUES!r}"
    )
