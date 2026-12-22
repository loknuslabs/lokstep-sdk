"""Official LokSTEP Python SDK."""

from lokstep.errors import LokSTEPError, RegistrationClosedError

__all__ = ["LokSTEP", "LokSTEPConfig", "LokSTEPError", "RegistrationClosedError"]
__version__ = "0.5.1"


def __getattr__(name: str):
    if name == "LokSTEP":
        from lokstep.client import LokSTEP

        return LokSTEP
    if name == "LokSTEPConfig":
        from lokstep.config import LokSTEPConfig

        return LokSTEPConfig
    raise AttributeError(name)
