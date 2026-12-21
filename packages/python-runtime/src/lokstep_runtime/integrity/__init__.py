"""Per-file integrity: ``lokstep.toml`` config, tree hashing (CI) and verification (startup)."""

from lokstep_runtime.integrity.config import IntegrityConfig, effective_globs, load_config
from lokstep_runtime.integrity.hasher import HashError, build_checksum_document, hash_tree
from lokstep_runtime.integrity.verifier import verify_integrity, verify_tree

__all__ = [
    "HashError",
    "IntegrityConfig",
    "build_checksum_document",
    "effective_globs",
    "hash_tree",
    "load_config",
    "verify_integrity",
    "verify_tree",
]
