"""
Origin parity with ``lokstep-services`` (ruling R27).

``CASES`` is copied verbatim from ``lokstep-services/tests/configuration/test_origin.py`` (between
the BEGIN/END markers). The backend is the producer of ``api.base_url``: every value it accepts must
be accepted here with an identical normalization. Values it refuses (``None``) may still be accepted
by the runtime, so they are not asserted.
"""

import pytest

from lokstep_runtime.manifest.keyring import origin_of
from lokstep_runtime.manifest.loader import _api_origin, _Shape

# --- BEGIN SHARED CASES (copy verbatim) ---
CASES = [
    ("https://lokstep-api.example", "https://lokstep-api.example"),
    ("https://lokstep-api.example/", "https://lokstep-api.example"),
    ("HTTPS://LokStep-API.Example", "https://lokstep-api.example"),
    ("https://lokstep-api.example:443", "https://lokstep-api.example"),
    ("https://lokstep-api.example:443/", "https://lokstep-api.example"),
    ("https://lokstep-api.example:8443", "https://lokstep-api.example:8443"),
    ("https://lokstep-api.example:", "https://lokstep-api.example"),
    ("https://lokstep-api.example:0", "https://lokstep-api.example:0"),
    ("https://lokstep-api.example.", "https://lokstep-api.example."),
    ("https://[::1]", "https://[::1]"),
    ("https://[::1]:8443", "https://[::1]:8443"),
    ("https://[::1]:443", "https://[::1]"),
    ("https://[fe80::1%25eth0]", "https://[fe80::1%25eth0]"),
    ("https://lokstep-api.example:abc", None),
    ("https://lokstep-api.example:99999", None),
    ("https://lokstep-api.example:-1", None),
    ("https://lokstep-api.example/api", None),
    ("https://lokstep-api.example/api/", None),
    ("https://lokstep-api.example?x=1", None),
    ("https://lokstep-api.example?", None),
    ("https://lokstep-api.example#f", None),
    ("https://lokstep-api.example#", None),
    ("https://user@lokstep-api.example", None),
    ("https://user:pw@lokstep-api.example", None),
    ("https://lokstep-api.example\\evil", None),
    ("https://lokstep-api.example\\", None),
    ("https://lokstep\tapi.example", None),
    ("https://lokstep api.example", None),
    ("https://lokstep-api.example\n", None),
    (" https://lokstep-api.example", None),
    ("https://lokstep-api.example ", None),
    ("lokstep-api.example", None),
    ("//lokstep-api.example", None),
    ("https://", None),
    ("ftp://lokstep-api.example", None),
    ("", None),
]
# --- END SHARED CASES ---

ACCEPTED = [(value, expected) for value, expected in CASES if expected is not None]


def test_the_table_has_accepted_cases():
    assert len(ACCEPTED) >= 10


@pytest.mark.parametrize(("value", "expected"), ACCEPTED, ids=[repr(v) for v, _ in ACCEPTED])
def test_origin_of_accepts_what_the_backend_accepts(value, expected):
    assert origin_of(value) == expected


@pytest.mark.parametrize(("value", "expected"), ACCEPTED, ids=[repr(v) for v, _ in ACCEPTED])
def test_manifest_base_url_accepts_what_the_backend_accepts(value, expected):
    assert _api_origin(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "https://lokstep-api.example\x00",
        "https://lokstep\x00api.example",
        "https://lokstep-api.example\x1b",
        "https://lokstep-api.example\x7f",
        "https://lokstep\x01api.example:8443",
        "https://lokstep-api.example/\x08",
    ],
    ids=["nul-end", "nul-mid", "esc", "del", "soh", "backspace-path"],
)
def test_control_characters_are_refused(value):
    # The backend refuses them, so LokSTEP never sends them; the runtime must refuse them too.
    with pytest.raises(ValueError, match="control"):
        origin_of(value)
    with pytest.raises(_Shape):
        _api_origin(value)
