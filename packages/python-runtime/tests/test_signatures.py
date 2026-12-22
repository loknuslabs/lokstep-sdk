import base64
from datetime import UTC, datetime, timedelta

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from helpers import DEFAULT_APP_ID, DEFAULT_ISSUED_AT, Root, b64

from lokstep_runtime import ErrorCode, ValidationFailure
from lokstep_runtime.manifest.canonical import canonicalize
from lokstep_runtime.manifest.signatures import (
    decode_b64_strict,
    parse_timestamp,
    verify_envelope,
)

PAYLOAD = canonicalize({"hello": "world", "n": 1})


@pytest.fixture
def root():
    return Root()


@pytest.fixture
def app_key(root):
    return root.certify()


def verify(envelope, keyring, *, payload=PAYLOAD, issued_at=DEFAULT_ISSUED_AT, **kwargs):
    return verify_envelope(
        payload,
        envelope,
        keyring,
        issued_at=issued_at,
        expected_app_id=kwargs.pop("expected_app_id", DEFAULT_APP_ID),
        **kwargs,
    )


def expect(code, *args, **kwargs):
    with pytest.raises(ValidationFailure) as info:
        verify(*args, **kwargs)
    assert info.value.code is code, info.value.detail
    return info.value


def test_valid_envelope_returns_the_root(root, app_key):
    entry = verify(app_key.envelope(PAYLOAD), root.keyring())
    assert entry == root.entry


def test_validity_bounds_are_inclusive(root):
    key = root.certify(not_before=DEFAULT_ISSUED_AT, not_after=DEFAULT_ISSUED_AT)
    assert verify(key.envelope(PAYLOAD), root.keyring()) == root.entry


@pytest.mark.parametrize("delta", [timedelta(seconds=1), timedelta(days=400)])
def test_issued_at_after_not_after_is_refused(root, delta):
    key = root.certify(not_after=DEFAULT_ISSUED_AT - delta)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, key.envelope(PAYLOAD), root.keyring())


def test_issued_at_before_not_before_is_refused(root):
    key = root.certify(not_before=DEFAULT_ISSUED_AT + timedelta(seconds=1))
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, key.envelope(PAYLOAD), root.keyring())


def test_validity_ignores_the_local_clock(root):
    # A certificate long expired by wall-clock time still verifies at the document's issued_at (D7).
    old = datetime(2001, 1, 1, tzinfo=UTC)
    key = root.certify(not_before=old, not_after=old + timedelta(days=1))
    assert verify(key.envelope(PAYLOAD), root.keyring(), issued_at=old) == root.entry


def test_naive_issued_at_is_a_programming_error(root, app_key):
    with pytest.raises(TypeError):
        verify(app_key.envelope(PAYLOAD), root.keyring(), issued_at=datetime(2026, 12, 21))


def test_certificate_for_another_app_is_refused(root):
    key = root.certify(app_id="00000000-0000-4000-8000-000000000000")
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, key.envelope(PAYLOAD), root.keyring())


def test_unknown_root_is_refused(root, app_key):
    other = Root(kid="root-other")
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, app_key.envelope(PAYLOAD), other.keyring())


def test_empty_keyring_fails_closed(app_key):
    from lokstep_runtime.manifest.keyring import Keyring

    expect(ErrorCode.KEY_CERTIFICATE_INVALID, app_key.envelope(PAYLOAD), Keyring(roots={}))


def test_root_kid_present_but_other_key_signed_the_certificate(root, app_key):
    impostor = Root(kid=root.kid)  # same kid, different key
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, app_key.envelope(PAYLOAD), impostor.keyring())


def test_tampered_payload_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    expect(
        ErrorCode.MANIFEST_SIGNATURE_INVALID,
        envelope,
        root.keyring(),
        payload=PAYLOAD.replace(b"world", b"worle"),
    )


def test_signature_error_code_is_configurable(root, app_key):
    envelope = app_key.envelope(b"other")
    expect(
        ErrorCode.CHECKSUM_SIGNATURE_INVALID,
        envelope,
        root.keyring(),
        signature_error=ErrorCode.CHECKSUM_SIGNATURE_INVALID,
    )


def test_payload_signed_by_another_key_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["signature"] = b64(Ed25519PrivateKey.generate().sign(PAYLOAD))
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, envelope, root.keyring())


def test_envelope_kid_must_equal_certificate_kid(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["kid"] = "app-somebody-else"
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring())


def test_extra_certificate_fields_are_accepted_when_signed(root):
    key = root.certify(extra={"issuer": "lokstep", "serial": 7})
    assert verify(key.envelope(PAYLOAD), root.keyring()) == root.entry


def test_certificate_field_added_after_signing_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate"]["issuer"] = "mallory"
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring())


def test_certificate_with_float_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate"]["weight"] = 1.5
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring())


def test_extra_envelope_fields_are_ignored(root, app_key):
    # License responses carry their payload next to the envelope fields.
    envelope = {"payload": {"valid": True}, **app_key.envelope(PAYLOAD)}
    assert verify(envelope, root.keyring()) == root.entry


REQUIRED_CERT_FIELDS = [
    "schema_version",
    "alg",
    "kid",
    "app_id",
    "public_key",
    "not_before",
    "not_after",
    "root_kid",
]


@pytest.mark.parametrize("field", REQUIRED_CERT_FIELDS)
def test_every_certificate_field_is_required(root, field):
    # Re-sign the reduced certificate so only the missing field can be the reason.
    key = root.certify()
    del key.certificate[field]
    key.certificate_signature = root.sign(canonicalize(key.certificate))
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, key.envelope(PAYLOAD), root.keyring())


@pytest.mark.parametrize(
    "field, value",
    [
        ("schema_version", 2),
        ("schema_version", "1"),
        ("schema_version", True),
        ("alg", "ed25519"),
        ("alg", "RS256"),
        ("kid", ""),
        ("kid", 7),
        ("app_id", 7),
        ("app_id", None),
        ("public_key", 7),
        ("public_key", b64(b"\x00" * 31)),
        ("public_key", b64(b"\x00" * 33)),
        ("not_before", "2026-12-20T10:00:00+00:00"),
        ("not_before", "2026-12-20T10:00:00.000Z"),
        ("not_before", "2026-12-20 10:00:00Z"),
        ("not_after", "2027-13-01T00:00:00Z"),
        ("not_after", "2027-1-01T00:00:00Z"),
        ("not_after", 1798000000),
        ("root_kid", ""),
        ("root_kid", ["root-test-1"]),
    ],
)
def test_certificate_field_types_are_validated(root, field, value):
    key = root.certify()
    key.certificate[field] = value
    key.certificate_signature = root.sign(canonicalize(key.certificate))
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, key.envelope(PAYLOAD), root.keyring())


@pytest.mark.parametrize(
    "field, value",
    [
        ("schema_version", 2),
        ("schema_version", True),
        ("alg", "EdDSA"),
        ("kid", None),
        ("signature", None),
        ("certificate", "not-an-object"),
        ("certificate_signature", None),
    ],
)
def test_envelope_field_types_are_validated(root, app_key, field, value):
    envelope = app_key.envelope(PAYLOAD)
    envelope[field] = value
    with pytest.raises(ValidationFailure) as info:
        verify(envelope, root.keyring())
    assert info.value.code in {
        ErrorCode.MANIFEST_SIGNATURE_INVALID,
        ErrorCode.KEY_CERTIFICATE_INVALID,
    }


@pytest.mark.parametrize(
    "field",
    ["schema_version", "kid", "alg", "signature", "certificate", "certificate_signature"],
)
def test_every_envelope_field_is_required(root, app_key, field):
    envelope = app_key.envelope(PAYLOAD)
    del envelope[field]
    with pytest.raises(ValidationFailure):
        verify(envelope, root.keyring())


@pytest.mark.parametrize("envelope", [None, [], "sig", 1])
def test_envelope_must_be_an_object(root, envelope):
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, envelope, root.keyring())


def _mangle_signature(sig_b64, how):
    raw = base64.b64decode(sig_b64)
    if how == "short":
        return b64(raw[:-1])
    if how == "long":
        return b64(raw + b"\x00")
    if how == "urlsafe":
        return base64.urlsafe_b64encode(raw).decode().replace("=", "") + "-_"
    if how == "unpadded":
        return sig_b64.rstrip("=")
    if how == "whitespace":
        return sig_b64[:10] + "\n" + sig_b64[10:]
    if how == "non_ascii":
        return sig_b64[:-3] + "\u00e9=="
    raise AssertionError(how)


@pytest.mark.parametrize("how", ["short", "long", "urlsafe", "unpadded", "whitespace", "non_ascii"])
def test_payload_signature_encoding_is_strict(root, app_key, how):
    envelope = app_key.envelope(PAYLOAD)
    envelope["signature"] = _mangle_signature(envelope["signature"], how)
    expect(ErrorCode.MANIFEST_SIGNATURE_INVALID, envelope, root.keyring())


@pytest.mark.parametrize("how", ["short", "long", "urlsafe", "unpadded", "whitespace", "non_ascii"])
def test_certificate_signature_encoding_is_strict(root, app_key, how):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate_signature"] = _mangle_signature(envelope["certificate_signature"], how)
    expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring())


def test_decode_b64_strict_round_trip_only():
    assert decode_b64_strict(b64(b"\x01\x02\x03")) == b"\x01\x02\x03"
    # 'AB==' decodes like 'AA==' leniently, but is not the canonical encoding of any byte string.
    with pytest.raises(ValueError):
        decode_b64_strict("AB==")
    for bad in ["", "A", "AA=", "A===", "AA==\n", " AA==", "AA-_", 5, None, b"AA=="]:
        with pytest.raises(ValueError):
            decode_b64_strict(bad)


def test_decode_b64_strict_empty_allowed_only_when_asked():
    assert decode_b64_strict("", allow_empty=True) == b""


def test_parse_timestamp():
    assert parse_timestamp("2026-12-21T10:00:00Z") == DEFAULT_ISSUED_AT
    for bad in [
        "2026-12-21T10:00:00",
        "2026-12-21T10:00:00z",
        "2026-12-21T10:00:00+00:00",
        "2026-12-21T10:00:60Z",
        "\u0662026-12-21T10:00:00Z",
        " 2026-12-21T10:00:00Z",
        None,
    ]:
        with pytest.raises(ValueError):
            parse_timestamp(bad)


# --- lone surrogates and untrusted strings (fix round 1) ---------------------------------

from lokstep_runtime.manifest.signatures import verify_document  # noqa: E402


def _encodable(failure):
    str(failure).encode("utf-8")
    failure.detail.encode("utf-8")


def test_surrogate_in_certificate_value_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate"]["issuer"] = "lok\ud800step"
    _encodable(expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring()))


def test_surrogate_in_certificate_key_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate"]["\udc00"] = 1
    _encodable(expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring()))


def test_surrogate_in_kid_is_refused_and_reported_safely(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["kid"] = envelope["certificate"]["kid"] = "app-\ud800"
    _encodable(expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring()))


def test_surrogate_in_envelope_kid_only(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["kid"] = "app-\ud800"
    _encodable(expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring()))


def test_surrogate_in_root_kid_is_refused(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["certificate"]["root_kid"] = "root-\ud800"
    _encodable(expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring()))


def test_surrogate_app_id_mismatch_is_reported_safely(root, app_key):
    failure = expect(
        ErrorCode.KEY_CERTIFICATE_INVALID,
        app_key.envelope(PAYLOAD),
        root.keyring(),
        expected_app_id="app-\ud800",
    )
    _encodable(failure)
    assert "'app-\\ud800'" in failure.detail


def test_untrusted_values_are_quoted_in_details(root, app_key):
    envelope = app_key.envelope(PAYLOAD)
    envelope["kid"] = "evil\nINFO forged log line"
    failure = expect(ErrorCode.KEY_CERTIFICATE_INVALID, envelope, root.keyring())
    assert "\n" not in failure.detail


def test_verify_document_round_trip(root, app_key):
    document = {"hello": "world", "n": 1}
    envelope = app_key.envelope(canonicalize(document))
    assert (
        verify_document(
            document,
            envelope,
            root.keyring(),
            issued_at=DEFAULT_ISSUED_AT,
            expected_app_id=DEFAULT_APP_ID,
        )
        == root.entry
    )


@pytest.mark.parametrize(
    "document",
    [
        {"payload": "lok\ud800"},
        {"\ud800": 1},
        {"n": 1.5},
        {"n": 2**60},
        {1: "non-str key"},
        {"s": {1, 2}},
    ],
)
def test_verify_document_maps_uncanonicalizable_payloads(root, app_key, document):
    envelope = app_key.envelope(PAYLOAD)
    with pytest.raises(ValidationFailure) as info:
        verify_document(
            document,
            envelope,
            root.keyring(),
            issued_at=DEFAULT_ISSUED_AT,
            expected_app_id=DEFAULT_APP_ID,
            signature_error=ErrorCode.LICENSE_RESPONSE_INVALID,
        )
    assert info.value.code is ErrorCode.LICENSE_RESPONSE_INVALID
    _encodable(info.value)


def test_verify_document_maps_deep_nesting(root, app_key):
    document: list = []
    for _ in range(100000):
        document = [document]
    with pytest.raises(ValidationFailure) as info:
        verify_document(
            document,
            app_key.envelope(PAYLOAD),
            root.keyring(),
            issued_at=DEFAULT_ISSUED_AT,
            expected_app_id=DEFAULT_APP_ID,
        )
    assert info.value.code is ErrorCode.MANIFEST_SIGNATURE_INVALID


def test_verify_document_wrong_signature_uses_signature_error(root, app_key):
    with pytest.raises(ValidationFailure) as info:
        verify_document(
            {"valid": True},
            app_key.envelope(PAYLOAD),
            root.keyring(),
            issued_at=DEFAULT_ISSUED_AT,
            expected_app_id=DEFAULT_APP_ID,
            signature_error=ErrorCode.LICENSE_RESPONSE_INVALID,
        )
    assert info.value.code is ErrorCode.LICENSE_RESPONSE_INVALID


@pytest.mark.parametrize(
    "mutate",
    [
        lambda e: e["certificate"].__setitem__("nested", {"deep": [{"x": "\ud800"}]}),
        lambda e: e["certificate"].__setitem__("tags", {"a", "b"}),
        lambda e: e["certificate"].__setitem__("n", float("nan")),
        lambda e: e.__setitem__("alg", ["Ed25519"]),
        lambda e: e.__setitem__("signature", "\ud800" * 4),
        lambda e: e.__setitem__("certificate_signature", "\ud800" * 4),
        lambda e: e["certificate"].__setitem__("public_key", "\ud800" * 4),
        lambda e: e["certificate"].__setitem__("not_after", "2027-12-21T10:00:00Z\ud800"),
    ],
)
def test_verify_envelope_only_raises_validation_failure(root, app_key, mutate):
    envelope = app_key.envelope(PAYLOAD)
    mutate(envelope)
    with pytest.raises(ValidationFailure) as info:
        verify(envelope, root.keyring())
    _encodable(info.value)
