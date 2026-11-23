"""Official LokSTEP Python SDK."""

from lokstep.errors import LokSTEPError

__all__ = ["LokSTEP", "LokSTEPConfig", "LokSTEPError"]
__version__ = "0.2.0"


def __getattr__(name: str):
    if name == "LokSTEP":
        from lokstep.client import LokSTEP

        return LokSTEP
    if name == "LokSTEPConfig":
        from lokstep.config import LokSTEPConfig

        return LokSTEPConfig
    raise AttributeError(name)
