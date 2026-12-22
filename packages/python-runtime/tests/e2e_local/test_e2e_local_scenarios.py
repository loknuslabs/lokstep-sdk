"""Acceptance scenarios A-E (design §13), startup grace (D18), activation limits and build
revocation, run against the real LokSTEP backend over HTTP by the real runtime.

Each build goes through the real ``lokstep-runtime`` CLI in a subprocess:
``prepare`` (app CI key) -> ``hash`` -> ``finalize`` -> ``register`` (fake ``sha256:`` digest),
which writes the four signed manifests into ``<tree>/lokstep/``. Each "start" is a separate
process (``validate_process.py``, the image interpreter under ``python -I -B``) calling
``lokstep_runtime.startup.validate`` with the keyring override enabled in-process by
``lokstep_runtime._testing`` (no environment variable can enable it), trusting only this run's
throwaway root, bound to ``http://127.0.0.1:<port>``.

Choices that keep the run fast and deterministic:

- The image interpreter is a throwaway venv holding a plain copy of ``lokstep_runtime`` and its
  dependency closure (``image_env.py``): the development venv installs the runtime editable,
  which ``hash`` rightly refuses. The R28 code-path check therefore runs for real.
- ``protect_site_packages = false``: the runtime and its closure in that venv are still hashed
  and verified (the SDK always protects them), nothing else is there. Nothing writes bytecode.
"""

from __future__ import annotations

import json
import os
import secrets
import subprocess
import threading
import time
from dataclasses import dataclass
from pathlib import Path

import pytest
from image_env import make_image_venv

from lokstep_runtime.manifest.keyring import KEYRING_ENV_VAR

pytestmark = pytest.mark.e2e_local

LICENSE_PATH = "/api/v1/runtime/license/validate/"
VERSIONS_PATH = "/api/v1/runtime/versions/check/"
# The CI subcommands run in a subprocess through the real CLI entry point. The wrapper only
# turns on the in-process keyring override so the CLI's own post-write verification checks the
# manifests against this run's root (a subprocess cannot be given it any other way).
CI_WRAPPER = (
    "import sys; from lokstep_runtime import _testing, cli; "
    "_testing.ALLOW_KEYRING_OVERRIDE = True; sys.exit(cli.main(sys.argv[1:]))"
)


@dataclass
class SealedBuild:
    name: str
    tree: Path
    build_id: str
    channel: str
    version: str
    manifest: dict

    @property
    def policy(self) -> dict:
        return self.manifest["policy"]


class Builder:
    def __init__(self, backend, python: Path):
        self.backend = backend
        self.python = python
        self.trees = backend.run_dir / "trees"
        self.trees.mkdir(exist_ok=True)
        self.log: list[str] = []

    def _env(self) -> dict[str, str]:
        return {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(self.backend.run_dir),
            "PYTHONDONTWRITEBYTECODE": "1",
            "LOKSTEP_CI_KEY": self.backend.seed.ci_key,
            KEYRING_ENV_VAR: str(self.backend.keyring_path),
        }

    def cli(self, *args: str, wrapper: bool = True) -> subprocess.CompletedProcess:
        command = [str(self.python), "-I", "-B"]
        command += ["-c", CI_WRAPPER] if wrapper else ["-m", "lokstep_runtime"]
        done = subprocess.run([*command, *args], env=self._env(), capture_output=True, timeout=180)
        shown = " ".join(a if not a.startswith("/") else Path(a).name for a in args[:1])
        self.log.append(f"$ lokstep-runtime {shown} ... -> exit {done.returncode}")
        if done.returncode != 0:
            raise AssertionError(
                f"lokstep-runtime {args[0]} exited {done.returncode}:\n"
                f"{done.stdout.decode(errors='replace')}\n{done.stderr.decode(errors='replace')}"
            )
        return done

    @staticmethod
    def _fields(done: subprocess.CompletedProcess) -> dict[str, str]:
        out = {}
        for line in done.stdout.decode().splitlines():
            key, sep, value = line.partition("=")
            if sep:
                out[key] = value
        return out

    def make_tree(self, name: str) -> Path:
        tree = (self.trees / name).resolve()
        (tree / "pkg").mkdir(parents=True)
        (tree / "media").mkdir()
        (tree / "app.py").write_text("from pkg.core import main\n\nmain()\n")
        (tree / "pkg/__init__.py").write_text("")
        (tree / "pkg/core.py").write_text(f"def main():\n    print('e2e app {name}')\n")
        (tree / "media/upload.txt").write_text("user data, not protected\n")
        (tree / "lokstep.toml").write_text(
            "[lokstep]\n"
            f'app_id = "{self.backend.seed.app_id}"\n'
            f'root = "{self.backend.image_root}"\n'
            "\n[integrity]\n"
            'include = ["**/*"]\n'
            'exclude = ["media/**", "runtime/**", "logs/**", ".env*"]\n'
            "protect_site_packages = false\n"
        )
        return tree

    def build(self, name: str, channel: str, version: str) -> SealedBuild:
        tree = self.make_tree(name)
        with self.backend.mounted(tree) as root:
            build_id = self._seal(root, name, channel, version)
        manifest = json.loads((tree / "lokstep/runtime-manifest.json").read_bytes())
        assert manifest["build"]["id"] == build_id
        assert sorted(p.name for p in (tree / "lokstep").iterdir()) == [
            "checksums.json",
            "checksums.json.sig",
            "runtime-manifest.json",
            "runtime-manifest.json.sig",
        ]
        policy = manifest["policy"]
        print(
            f"[build] {name}: {channel} {version} build_id={build_id} "
            f"licensing={policy['licensing']} updates={policy['updates']} "
            f"node_revisions={policy['node_revisions']} (prepare/hash/finalize/register: exit 0)"
        )
        return SealedBuild(name, tree, build_id, channel, version, manifest)

    def _seal(self, root: Path, name: str, channel: str, version: str) -> str:
        """prepare -> hash -> finalize -> register, with the tree mounted at the image root."""
        api = self.backend.origin
        app_id = self.backend.seed.app_id
        out = root / "lokstep"
        prepared = self._fields(
            self.cli(
                "prepare",
                "--api", api,
                "--app-id", app_id,
                "--version", version,
                "--channel", channel,
                "--distribution", "docker",
                "--platform", "linux",
                "--architecture", "amd64",
                "--component", "server",
                "--out", str(out),
            )
        )  # fmt: skip
        build_id = prepared["build_id"]
        files = self.backend.run_dir / f"files-{name}.json"
        files.write_bytes(
            self.cli("hash", "--config", str(root / "lokstep.toml"), wrapper=False).stdout
        )
        self.cli(
            "finalize",
            "--api", api,
            "--build-id", build_id,
            "--app-id", app_id,
            "--files", str(files),
            "--out", str(out),
        )  # fmt: skip
        registered = self._fields(
            self.cli(
                "register",
                "--api", api,
                "--build-id", build_id,
                "--image-repository", "ghcr.io/example/e2e-app",
                "--image-digest", "sha256:" + secrets.token_hex(32),
                "--release-link", f"https://example.invalid/e2e/releases/{version}",
            )
        )  # fmt: skip
        assert registered["status"] == "registered", registered
        return build_id


VALIDATE_SCRIPT = Path(__file__).with_name("validate_process.py")


@dataclass
class Start:
    """What one validation process reported."""

    ok: bool
    exit_code: int
    errors: list[dict]
    build: dict | None
    policy: dict | None
    license: dict | None
    update_check_started: bool
    update_check_finished: bool
    logs: str

    @property
    def code(self) -> str:
        assert not self.ok, f"validation unexpectedly succeeded:\n{self.logs}"
        return self.errors[0]["code"]


def run_validate(backend, build: SealedBuild, store: Path, license_key: str | None, **kw) -> Start:
    """One process start of the sealed tree, in the image interpreter (``validate_process.py``)."""
    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "HOME": str(backend.run_dir),
        KEYRING_ENV_VAR: str(backend.keyring_path),
    }
    if license_key:
        env["LOKSTEP_LICENSE_KEY"] = license_key
    with backend.mounted(build.tree) as root:
        command = [
            str(backend.image_python),
            "-I",
            "-B",
            str(VALIDATE_SCRIPT),
            str(root),
            str(store),
        ]
        if kw.get("now_offset_hours"):
            command += ["--now-offset-hours", str(kw["now_offset_hours"])]
        done = subprocess.run(command, env=env, capture_output=True, text=True, timeout=120)
    for line in done.stdout.splitlines():
        if line.startswith("E2E_RESULT="):
            data = json.loads(line[len("E2E_RESULT=") :])
            assert data["exit_code"] == done.returncode, (data, done.returncode)
            start = Start(**data, logs=done.stderr)
            outcome = "ok" if start.ok else start.errors[0]["code"]
            lic = start.license or {}
            print(
                f"[start] {build.name} store={store.name} key={'set' if license_key else 'none'}"
                f" lokstep={'up' if backend.running else 'DOWN'}"
                + (f" now+{kw['now_offset_hours']}h" if kw.get("now_offset_hours") else "")
                + f" -> exit {start.exit_code} {outcome}"
                + (
                    f" license.code={lic.get('code')} unreachable={lic.get('unreachable')}"
                    if lic
                    else ""
                )
            )
            return start
    raise AssertionError(
        f"validation process exited {done.returncode}:\n{done.stdout}\n{done.stderr}"
    )


def installation_id(store: Path) -> str:
    return (store / "installation-id").read_text()


def license_rows(backend, key: str) -> dict:
    rows = backend.orm(
        "from catalog.models.license_models import LicenseActivation\n"
        "from catalog.models.validation_event_models import LicenseValidationEvent\n"
        f"key = {key!r}\n"
        "result = {\n"
        "  'events': list(LicenseValidationEvent.objects.filter(license_id=key).order_by('at')"
        ".values_list('outcome', 'installation_id', 'build_id', 'dev_mode')),\n"
        "  'activations': list(LicenseActivation.objects.filter(license_id=key)"
        ".values_list('machine_id', 'channel', 'is_active')),\n"
        "}\n"
    )
    print(f"[db] key ****{key[-4:]}: events={rows['events']} activations={rows['activations']}")
    return rows


def policy_node(backend, channel: str) -> dict:
    response = backend.admin("GET", "enforcement/policy/")
    assert response.status_code == 200, response.text
    for node in response.json()["nodes"]:
        if node["channel"] == channel and not node["distribution"] and not node["version"]:
            return node
    raise AssertionError(f"no {channel} node in {response.text}")


def patch_node(backend, node_id: str, settings: dict) -> dict:
    response = backend.admin("PATCH", f"enforcement/policy/{node_id}/", {"settings": settings})
    assert response.status_code == 200, response.text
    body = response.json()
    print(
        f"[admin] PATCH {body['scope_key'] if 'scope_key' in body else body['channel']} node "
        f"{settings} -> {response.status_code}, revision {body['revision']}"
    )
    return response.json()


def revision_of(build: SealedBuild, node_id: str) -> int:
    return dict((nid, rev) for nid, rev in build.policy["node_revisions"])[node_id]


# --- fixtures ------------------------------------------------------------------------------


@pytest.fixture(scope="session")
def builder(backend) -> Builder:
    backend.image_python = make_image_venv(backend.run_dir)
    return Builder(backend, backend.image_python)


@pytest.fixture(scope="session")
def dev_build(builder) -> SealedBuild:
    build = builder.build("dev-a", "dev", "1.0.0-dev.1")
    assert build.policy["licensing"] == {"required": True, "grace_hours": 0}
    return build


@pytest.fixture(scope="session")
def beta_build(builder) -> SealedBuild:
    build = builder.build("beta-limits", "beta", "1.1.0-beta.5")
    assert build.policy["licensing"]["required"] is True
    return build


@pytest.fixture
def stores(backend, request):
    root = backend.run_dir / "stores" / request.node.name

    def _store(name: str) -> Path:
        return root / name

    return _store


@pytest.fixture
def server_up(backend):
    """Tests that stop LokSTEP get it back afterwards, whatever happens."""
    yield backend
    if not backend.running:
        backend.start()


# --- scenarios -----------------------------------------------------------------------------


def test_a_dev_build_validates_online_once(backend, dev_build, stores):
    """A: a dev build (licensing required, grace 0) validates online with a development key."""
    key = backend.seed.licenses["dev_a"]
    store = stores("a")

    result = run_validate(backend, dev_build, store, key)

    assert result.ok, result.logs
    assert result.license["valid"] and not result.license["unreachable"], result.license
    assert result.build["id"] == dev_build.build_id and result.build["channel"] == "dev"
    rows = license_rows(backend, key)
    assert rows["events"] == [["VALID", installation_id(store), dev_build.build_id, False]]
    assert rows["activations"] == [[installation_id(store), "dev", True]]


def test_b_stable_without_licensing_never_calls_lokstep(backend, builder, stores):
    """B: stable, licensing off and updates off: no license request, no request at all."""
    stable = policy_node(backend, "stable")
    patch_node(backend, stable["id"], {"update_check_enabled": False})
    try:
        build = builder.build("stable-b", "stable", "1.0.0")
    finally:
        patch_node(backend, stable["id"], {"update_check_enabled": None})
    assert build.policy["licensing"] == {"required": False, "grace_hours": 72}
    assert build.policy["updates"]["enabled"] is False
    events_before = backend.orm(
        "from catalog.models.validation_event_models import LicenseValidationEvent\n"
        "result = LicenseValidationEvent.objects.count()\n"
    )
    requests_before = backend.all_request_lines()
    license_before = backend.request_lines(LICENSE_PATH)

    result = run_validate(backend, build, stores("b"), license_key=None)
    time.sleep(0.5)
    print(
        "[server] requests during the start: "
        f"{len(backend.all_request_lines()) - len(requests_before)}"
        f" (license route: {len(backend.request_lines(LICENSE_PATH)) - len(license_before)})"
    )

    assert result.ok, result.logs
    assert result.license is None and not result.update_check_started
    assert backend.request_lines(LICENSE_PATH) == license_before
    assert backend.all_request_lines() == requests_before, "the runtime sent a request"
    assert (
        backend.orm(
            "from catalog.models.validation_event_models import LicenseValidationEvent\n"
            "result = LicenseValidationEvent.objects.count()\n"
        )
        == events_before
    )


def test_c_file_modified_after_sealing_is_refused(backend, builder, stores):
    """C: change a protected file after sealing -> CHECKSUM_MISMATCH (exit 2)."""
    build = builder.build("stable-c", "stable", "1.0.2")
    assert run_validate(backend, build, stores("c"), None).ok, "the sealed tree must verify first"

    with open(build.tree / "pkg/core.py", "a", encoding="utf-8") as handle:
        handle.write("print('tampered')\n")
    result = run_validate(backend, build, stores("c"), None)

    assert result.code == "CHECKSUM_MISMATCH", result.logs
    print(f"[refusal] {result.errors[0]}")
    assert "pkg/core.py" in result.errors[0]["detail"]
    assert result.exit_code == 2


def test_d_policy_change_reaches_next_build_only(backend, builder):
    """D: change the beta node -> the next prepare gets the new revision; old snapshot unchanged."""
    old = builder.build("beta-d1", "beta", "1.1.0-beta.1")
    beta = policy_node(backend, "beta")
    old_snapshot = backend.admin("GET", f"builds/{old.build_id}/enforcement/")
    assert old_snapshot.status_code == 200, old_snapshot.text
    assert revision_of(old, beta["id"]) == beta["revision"]
    old_grace = old.policy["licensing"]["grace_hours"]
    new_grace = old_grace + 24

    changed = patch_node(backend, beta["id"], {"license_grace_hours": new_grace})
    new = builder.build("beta-d2", "beta", "1.1.0-beta.2")

    assert changed["revision"] == beta["revision"] + 1
    assert revision_of(new, beta["id"]) == beta["revision"] + 1
    assert new.policy["licensing"]["grace_hours"] == new_grace
    after = backend.admin("GET", f"builds/{old.build_id}/enforcement/")
    assert after.status_code == 200 and after.json() == old_snapshot.json()
    print(
        f"[admin] GET old build snapshot before/after the change: identical "
        f"({len(after.content)} bytes); beta node revision "
        f"{beta['revision']} -> {changed['revision']}"
    )
    assert json.loads((old.tree / "lokstep/runtime-manifest.json").read_bytes()) == old.manifest
    assert old.policy["licensing"]["grace_hours"] == old_grace


def test_e_stable_with_updates_starts_while_lokstep_is_down(backend, builder, stores, server_up):
    """E: stable, updates on, LokSTEP stopped -> still starts; the update check only warns."""
    build = builder.build("stable-e", "stable", "1.0.1")
    assert build.policy["updates"] == {"enabled": True, "check_on_startup": True}
    assert build.policy["licensing"]["required"] is False

    backend.stop()
    result = run_validate(backend, build, stores("e"), None)

    assert result.ok, result.logs
    assert result.update_check_started and result.update_check_finished
    assert "UPDATE_API_UNAVAILABLE" in result.logs
    print("[log] " + next(line for line in result.logs.splitlines() if "UPDATE_API" in line))


def test_grace_survives_restart_then_expires(backend, builder, stores, server_up):
    """D18: online once, LokSTEP stopped, restart -> starts on the stored answer; past grace: no."""
    build = builder.build("beta-grace", "beta", "1.1.0-beta.3")
    grace = build.policy["licensing"]["grace_hours"]
    assert build.policy["licensing"]["required"] is True and grace > 0
    key = backend.seed.licenses["beta_grace"]
    store = stores("grace")

    online = run_validate(backend, build, store, key)
    assert online.ok and not online.license["unreachable"], online.logs
    assert (store / "license-envelope.json").exists()

    backend.stop()
    restarted = run_validate(backend, build, store, key)
    assert restarted.ok, restarted.logs
    assert (
        restarted.license["unreachable"] and restarted.license["code"] == "LICENSE_API_UNAVAILABLE"
    )
    assert restarted.license["grace_until"] is not None
    assert "running on the stored license response" in restarted.logs
    print("[log] " + next(line for line in restarted.logs.splitlines() if "stored license" in line))

    expired = run_validate(backend, build, store, key, now_offset_hours=grace + 0.25)
    assert expired.code == "LICENSE_GRACE_EXPIRED", expired.logs
    print(f"[refusal] {expired.errors[0]}")
    assert expired.exit_code == 3

    backend.start()
    rows = license_rows(backend, key)
    assert [event[0] for event in rows["events"]] == ["VALID"], (
        "offline starts must not reach LokSTEP"
    )


def test_second_installation_hits_activation_limit(backend, beta_build, stores):
    """Two installations (two stores), one license and channel, limit 1 -> the second is refused."""
    key = backend.seed.licenses["beta_two"]
    first, second = stores("installation-1"), stores("installation-2")

    assert run_validate(backend, beta_build, first, key).ok
    refused = run_validate(backend, beta_build, second, key)
    again = run_validate(backend, beta_build, first, key)

    assert refused.code == "ACTIVATION_LIMIT_REACHED", refused.logs
    print(f"[refusal] {refused.errors[0]}")
    assert refused.exit_code == 3
    assert again.ok, again.logs
    assert installation_id(first) != installation_id(second)
    rows = license_rows(backend, key)
    assert rows["activations"] == [[installation_id(first), "beta", True]]
    assert [e[0] for e in rows["events"]] == ["VALID", "ACTIVATION_LIMIT_REACHED", "VALID"]


def test_two_replicas_share_one_activation(backend, beta_build, stores):
    """Two replicas start at once on one fresh shared store -> one installation, one activation."""
    key = backend.seed.licenses["beta_replicas"]
    store = stores("shared")
    results: list = [None, None]
    barrier = threading.Barrier(2)

    def replica(index: int) -> None:
        barrier.wait()
        results[index] = run_validate(backend, beta_build, store, key)

    threads = [threading.Thread(target=replica, args=(i,)) for i in range(2)]
    with backend.mounted(beta_build.tree):  # one image, two containers
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

    assert all(r is not None and r.ok for r in results), [r and r.logs for r in results]
    print(f"[store] one installation ID shared by both replicas: {installation_id(store)}")
    rows = license_rows(backend, key)
    # The limit is 1: a second installation ID would have been refused.
    assert rows["activations"] == [[installation_id(store), "beta", True]]
    assert [event[0] for event in rows["events"]] == ["VALID", "VALID"]


def test_revoked_build_is_refused(backend, builder, stores):
    """Revoke a registered build through the admin API -> the next validation is BUILD_REVOKED."""
    build = builder.build("dev-revoke", "dev", "1.0.0-dev.2")
    key = backend.seed.licenses["dev_revoke"]
    store = stores("revoke")
    assert run_validate(backend, build, store, key).ok

    response = backend.admin(
        "POST", f"builds/{build.build_id}/revoke/", {"reason": "e2e revocation"}
    )
    assert response.status_code == 200, response.text
    print(
        f"[admin] POST builds/{build.build_id}/revoke/ -> {response.status_code} "
        f"status={response.json().get('status')}"
    )
    result = run_validate(backend, build, store, key)

    assert result.code == "BUILD_REVOKED", result.logs
    print(f"[refusal] {result.errors[0]}")
    assert result.exit_code == 3
    assert not (store / "license-envelope.json").exists(), (
        "a signed refusal drops the stored answer"
    )
    rows = license_rows(backend, key)
    assert [event[0] for event in rows["events"]] == ["VALID", "BUILD_REVOKED"]
