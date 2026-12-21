"""The anonymous update check (design §7.2)."""

from lokstep_runtime.updates.checker import (
    MAX_UPDATE_RESPONSE_BYTES,
    UPDATE_CHECK_TIMEOUT_SECONDS,
    UpdateInfo,
    check_for_update,
    log_update_info,
    start_update_check,
)

__all__ = [
    "MAX_UPDATE_RESPONSE_BYTES",
    "UPDATE_CHECK_TIMEOUT_SECONDS",
    "UpdateInfo",
    "check_for_update",
    "log_update_info",
    "start_update_check",
]
