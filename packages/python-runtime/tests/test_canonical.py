import hashlib
import json
from decimal import Decimal
from pathlib import Path

import pytest

from lokstep_runtime.manifest import checksum_digest_statement
from lokstep_runtime.manifest.canonical import MAX_SAFE_INTEGER, canonicalize, parse_strict_json

VECTORS = Path(__file__).parent / "vectors"


def load_vectors(name):
    return json.loads((VECTORS / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", load_vectors("canonical.json"), ids=lambda case: case["name"])
def test_canonical_vectors(case):
    assert canonicalize(case["input"]) == case["output"].encode("utf-8")
    if "sha256" in case:
        assert hashlib.sha256(canonicalize(case["input"])).hexdigest() == case["sha256"]


def test_digest_statement_vector_matches_the_loader():
    """The statement the loader rebuilds is the one lokstep-services signs (shared vector)."""
    cases = load_vectors("canonical.json")
    case = next(c for c in cases if c["name"] == "checksum_digest_statement")
    statement = checksum_digest_statement(
        build_id=case["input"]["build_id"],
        checksum_manifest_sha256=case["input"]["checksum_manifest_sha256"],
        runtime_manifest_sha256=case["input"]["runtime_manifest_sha256"],
    )
    assert statement == case["input"]
    assert canonicalize(statement) == case["output"].encode("utf-8")
    assert hashlib.sha256(canonicalize(statement)).hexdigest() == case["sha256"]


def test_vector_file_has_cases():
    assert len(load_vectors("canonical.json")) >= 19


def test_vector_file_is_stable():
    # Same check as lokstep-services, so the two copies stay byte-identical by construction.
    raw = (VECTORS / "canonical.json").read_bytes()
    assert raw == (json.dumps(json.loads(raw), indent=2, ensure_ascii=True) + "\n").encode("ascii")


def test_tuples_serialize_as_arrays():
    assert canonicalize({"a": (1, "b")}) == b'{"a":[1,"b"]}'


def test_returns_utf8_bytes():
    assert canonicalize("caf\u00e9") == '"caf\u00e9"'.encode("utf-8")


@pytest.mark.parametrize("value", [1.5, 1.0, float("nan"), {"a": 0.1}, [2.0]])
def test_floats_are_rejected(value):
    with pytest.raises(TypeError):
        canonicalize(value)


@pytest.mark.parametrize("value", [{1: "a"}, {None: 1}, {"a": {(1,): 2}}])
def test_non_string_keys_are_rejected(value):
    with pytest.raises(TypeError):
        canonicalize(value)


@pytest.mark.parametrize("value", [{1, 2}, Decimal("1"), b"bytes", object()])
def test_unsupported_types_are_rejected(value):
    with pytest.raises(TypeError):
        canonicalize(value)


@pytest.mark.parametrize("value", [2**53, -(2**53), 12345678901234567890, {"a": [2**64]}])
def test_integers_outside_safe_range_are_rejected(value):
    with pytest.raises(TypeError):
        canonicalize(value)


def test_safe_integer_boundaries():
    assert MAX_SAFE_INTEGER == 2**53 - 1
    assert canonicalize([2**53 - 1, -(2**53 - 1)]) == b"[9007199254740991,-9007199254740991]"


def test_parse_strict_json_round_trips_canonical_bytes():
    raw = b'{"a":[1,true,null,"x"],"b":{}}'
    assert canonicalize(parse_strict_json(raw)) == raw


@pytest.mark.parametrize(
    "raw",
    [
        b'{"a":1,"a":2}',
        b'{"o":{"k":1,"k":1}}',
        b'{"a":1.5}',
        b'{"a":1e3}',
        b'{"a":NaN}',
        b'{"a":Infinity}',
        b'{"a":-Infinity}',
        b"\xef\xbb\xbf{}",
        b'{"a":"\xff"}',
        b"",
        b"{",
        b'{"a":1} x',
    ],
)
def test_parse_strict_json_rejects(raw):
    with pytest.raises(ValueError):
        parse_strict_json(raw)


# --- lone UTF-16 surrogates (fix round 1) -------------------------------------------------


@pytest.mark.parametrize(
    "raw",
    [
        b'{"a":"\\ud800"}',
        b'{"a":"x\\udfffy"}',
        b'{"\\udc00":1}',
        b'["ok","\\ud800"]',
        b'"\\udbff"',
        b'{"a":{"b":[{"c\\ud800":1}]}}',
        b'{"a":[[["\\ude00"]]]}',
        b'{"a":"\\ude00\\ud83d"}',
    ],
)
def test_parse_strict_json_rejects_lone_surrogates(raw):
    with pytest.raises(ValueError) as info:
        parse_strict_json(raw)
    str(info.value).encode("utf-8")  # the message itself is safe to print


def test_parse_strict_json_accepts_surrogate_pairs():
    assert parse_strict_json(b'{"e":"\\ud83d\\ude00"}') == {"e": "\U0001f600"}


def test_duplicate_key_message_is_ascii_safe():
    with pytest.raises(ValueError) as info:
        parse_strict_json('{"caf\u00e9":1,"caf\u00e9":2}')
    assert str(info.value).isascii()
