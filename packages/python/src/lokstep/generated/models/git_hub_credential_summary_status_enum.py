from typing import Literal

GitHubCredentialSummaryStatusEnum = Literal["active", "invalid", "revoked"]

GIT_HUB_CREDENTIAL_SUMMARY_STATUS_ENUM_VALUES: set[GitHubCredentialSummaryStatusEnum] = {
    "active",
    "invalid",
    "revoked",
}


def check_git_hub_credential_summary_status_enum(value: str) -> GitHubCredentialSummaryStatusEnum:
    if value in GIT_HUB_CREDENTIAL_SUMMARY_STATUS_ENUM_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GIT_HUB_CREDENTIAL_SUMMARY_STATUS_ENUM_VALUES!r}"
    )
