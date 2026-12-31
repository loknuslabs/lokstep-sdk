"""LokSTEP runtime enforcement: signed build manifests, protected-file integrity and licensing.

The runtime pins LokSTEP root public keys, verifies the signed manifests CI seals into the image
under ``/app/lokstep/``, and refuses to start when they do not check out. See ``docs/runtime.md``
in ``lokstep-sdk``.
"""

from lokstep_runtime.errors import ErrorCode, ValidationFailure

__version__ = "1.0.10"

__all__ = ["ErrorCode", "ValidationFailure", "__version__"]
