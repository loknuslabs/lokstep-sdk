"""Startup validation (design §10): the orchestrator, its result and the R28 code-path checks."""

from lokstep_runtime._state import is_validated
from lokstep_runtime.startup.code_paths import (
    ALLOWED_PYTHON_ENV_VARS,
    CODE_PATH_ENV_VARS,
    InterpreterPaths,
    check_code_paths,
    refused_environment,
)
from lokstep_runtime.startup.orchestrator import (
    DEFAULT_CONFIG_PATH,
    LICENSE_KEY_ENV_VAR,
    RuntimeConfig,
    StoreSource,
    validate,
)
from lokstep_runtime.startup.result import ValidationResult, exit_code_for

__all__ = [
    "ALLOWED_PYTHON_ENV_VARS",
    "CODE_PATH_ENV_VARS",
    "DEFAULT_CONFIG_PATH",
    "LICENSE_KEY_ENV_VAR",
    "InterpreterPaths",
    "RuntimeConfig",
    "StoreSource",
    "ValidationResult",
    "check_code_paths",
    "exit_code_for",
    "refused_environment",
    "is_validated",
    "validate",
]
