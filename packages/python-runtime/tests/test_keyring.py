import json
import logging

import pytest
from helpers import Root, b64

from lokstep_runtime import ErrorCode, ValidationFailure
from lokstep_runtime.manifest.keyring import (
    KEYRING_ENV_VAR,
    PRODUCTION_KEYRING,
    Keyring,
    RootEntry,
    load_keyring,
    origin_of,
)


def test_env_var_name():
    assert KEYRING_ENV_VAR == "LOKSTEP_RUNTIME_KEYRING"


def test_pinned_roots_are_exactly_the_known_ones():
    # A trust change must show up here too. Only the dev LokSTEP is running; production has no root.
    assert [
        (e.kid, e.public_key_b64, e.environment, e.api_origins)
        for e in PRODUCTION_KEYRING.roots.values()
    ] == [
        (
            "root-staging-2026",
            "Bl4WTEDyUz+v/eQdZRGXJqafaKK+uiavqo9H5S1hU2s=",
            "dev",
            ("https://api.lokstep.net",),
        )
    ]


def test_pinned_roots_are_bound_to_https_origins():
    for kid, entry in PRODUCTION_KEYRING.roots.items():
        assert kid == entry.kid
        assert entry.environment in {"dev", "production"}
        assert all(origin.startswith("https://") for origin in entry.api_origins)


def test_no_override_gives_the_production_keyring():
    assert load_keyring(None, allow_override=False) is PRODUCTION_KEYRING
    assert load_keyring(None, allow_override=True) is PRODUCTION_KEYRING
    assert load_keyring("", allow_override=True) is PRODUCTION_KEYRING


def write_keyring(tmp_path, data):
    path = tmp_path / "keyring.json"
    path.write_text(json.dumps(data) if not isinstance(data, str) else data, encoding="utf-8")
    return path


def test_override_is_ignored_unless_allowed(tmp_path, caplog):
    path = write_keyring(tmp_path, Root(kid="root-staging").keyring_json())
    with caplog.at_level(logging.WARNING, logger="lokstep_runtime"):
        keyring = load_keyring(str(path), allow_override=False)
    assert keyring is PRODUCTION_KEYRING
    assert "root-staging" not in keyring.roots
    assert "ignored" in caplog.text


def test_override_is_loaded_loudly_when_allowed(tmp_path, caplog):
    staging = Root(kid="root-staging", environment="staging")
    path = write_keyring(tmp_path, staging.keyring_json())
    with caplog.at_level(logging.WARNING, logger="lokstep_runtime"):
        keyring = load_keyring(path, allow_override=True)
    assert keyring.roots["root-staging"] == staging.entry
    for kid in PRODUCTION_KEYRING.roots:
        assert kid in keyring.roots
    assert "root-staging" in caplog.text
    assert "override" in caplog.text.lower()


@pytest.mark.parametrize(
    "data",
    [
        "not json",
        "[]",
        {},
        {"roots": {}},
        {"roots": [], "extra": 1},
        {"roots": ["root"]},
        {"roots": [{"kid": "r", "public_key": "x", "environment": "test"}]},
        {"roots": [{"kid": "r", "public_key": "x", "environment": "test", "api_origins": []}]},
    ],
)
def test_malformed_override_fails_closed(tmp_path, data):
    path = write_keyring(tmp_path, data)
    with pytest.raises(ValidationFailure) as info:
        load_keyring(path, allow_override=True)
    assert info.value.code is ErrorCode.KEY_CERTIFICATE_INVALID
    assert str(path) in info.value.detail


def _root_json(**changes):
    entry = Root().keyring_json()["roots"][0]
    entry.update(changes)
    return {"roots": [entry]}


@pytest.mark.parametrize(
    "changes",
    [
        {"public_key": b64(b"\x00" * 31)},
        {"public_key": "not base64!"},
        {"public_key": 5},
        {"kid": ""},
        {"environment": ""},
        {"api_origins": ["https://lokstep-api.test/api"]},
        {"api_origins": ["ftp://lokstep-api.test"]},
        {"api_origins": ["https://LOKSTEP-api.test"]},
        {"api_origins": ["https://lokstep-api.test:443"]},
        {"api_origins": "https://lokstep-api.test"},
        {"surprise": True},
    ],
)
def test_invalid_override_entries_fail_closed(tmp_path, changes):
    path = write_keyring(tmp_path, _root_json(**changes))
    with pytest.raises(ValidationFailure) as info:
        load_keyring(path, allow_override=True)
    assert info.value.code is ErrorCode.KEY_CERTIFICATE_INVALID


def test_duplicate_kids_fail_closed(tmp_path):
    entry = Root(kid="dup").keyring_json()["roots"][0]
    path = write_keyring(tmp_path, {"roots": [entry, dict(entry)]})
    with pytest.raises(ValidationFailure):
        load_keyring(path, allow_override=True)


def test_duplicate_json_keys_fail_closed(tmp_path):
    entry = json.dumps(Root().keyring_json()["roots"][0])
    path = write_keyring(tmp_path, '{"roots": [' + entry + '], "roots": []}')
    with pytest.raises(ValidationFailure):
        load_keyring(path, allow_override=True)


def test_missing_override_file_fails_closed(tmp_path):
    with pytest.raises(ValidationFailure) as info:
        load_keyring(tmp_path / "absent.json", allow_override=True)
    assert info.value.code is ErrorCode.KEY_CERTIFICATE_INVALID


def test_root_entry_validates_itself():
    good = Root().entry
    assert good.api_origins == ("https://lokstep-api.test",)
    with pytest.raises(ValueError):
        RootEntry(kid="r", public_key_b64="AA==", environment="test", api_origins=good.api_origins)
    with pytest.raises(ValueError):
        RootEntry(
            kid="r",
            public_key_b64=good.public_key_b64,
            environment="test",
            api_origins=("https://x.test/",),
        )


def test_root_entry_accepts_a_list_of_origins():
    good = Root().entry
    entry = RootEntry(
        kid="r",
        public_key_b64=good.public_key_b64,
        environment="test",
        api_origins=["https://a.test", "http://localhost:8000"],
    )
    assert entry.api_origins == ("https://a.test", "http://localhost:8000")


def test_keyring_kids_must_match_entries():
    entry = Root(kid="a").entry
    with pytest.raises(ValueError):
        Keyring(roots={"b": entry})
    with pytest.raises(TypeError):
        Keyring(roots={"a": "not an entry"})


@pytest.mark.parametrize(
    "url, origin",
    [
        ("https://lokstep-api.loknuslabs.io", "https://lokstep-api.loknuslabs.io"),
        ("https://lokstep-api.loknuslabs.io/", "https://lokstep-api.loknuslabs.io"),
        ("https://LOKSTEP-API.loknuslabs.io/prefix", "https://lokstep-api.loknuslabs.io"),
        ("HTTPS://lokstep.test:443", "https://lokstep.test"),
        ("http://localhost:80", "http://localhost"),
        ("http://localhost:8000/api", "http://localhost:8000"),
        ("https://lokstep.test:8443", "https://lokstep.test:8443"),
        ("http://[::1]:8000", "http://[::1]:8000"),
    ],
)
def test_origin_of(url, origin):
    assert origin_of(url) == origin


@pytest.mark.parametrize(
    "url",
    [
        "",
        "lokstep.test",
        "ftp://lokstep.test",
        "https://",
        "https://user:pw@lokstep.test",
        "https://user@lokstep.test",
        "https://lokstep.test:99999",
        "https://lokstep.test:abc",
        "https://lokstep.test?x=1",
        "https://lokstep.test#frag",
        "https://lok step.test",
        5,
    ],
)
def test_origin_of_rejects(url):
    with pytest.raises(ValueError):
        origin_of(url)


def test_keyring_roots_are_read_only():
    root = Root()
    keyring = root.keyring()
    with pytest.raises(TypeError):
        keyring.roots["x"] = root.entry
    with pytest.raises(TypeError):
        PRODUCTION_KEYRING.roots["x"] = root.entry
