"""The real LokSTEP backend as a local live server, for the cross-process e2e run.

``LocalBackend`` owns one throwaway run directory (under ``LOKSTEP_E2E_TMP``) holding a SQLite
database, the server log and the generated keys. It:

- generates a throwaway platform root key, ``LOKSTEP_ROOT_KID``, Fernet keys and ``SECRET_KEY``;
- runs ``manage.py migrate`` and ``runserver 127.0.0.1:<port>`` (no autoreloader) with
  ``DJANGO_SETTINGS_MODULE=configuration.e2e_settings`` and the backend's own interpreter;
- seeds an organization, an app (its policy tree and signing key are created by the backend
  itself), a staff user with a JWT for the admin API, an app CI key and license keys;
- writes the keyring override file the runtime trusts for this run (the root's public key,
  bound to ``http://127.0.0.1:<port>``);
- stops only the server process it started (by its PID), and can start it again on the same
  port and database (to make LokSTEP unreachable and back).

The backend signs every checksum manifest with ``"root": "/app"``, the image root of a Docker
build (``enforcement.services.manifest_builder.IMAGE_ROOT``), and the runtime refuses a tree
whose ``lokstep.toml`` root differs. ``/app`` cannot be created on a developer machine, so the
server is started through ``SERVER_LAUNCHER``, which sets that constant to this run's image root
(``<run_dir>/app``) in the server process only. Nothing in the backend repository changes.

Database checks run through ``manage.py shell -c`` so they use the backend's own models.
"""

from __future__ import annotations

import base64
import json
import os
import secrets
import shutil
import signal
import socket
import subprocess
import tempfile
import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

import httpx
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

JSON_MARKER = "E2E_JSON="
SERVER_LAUNCHER = (
    "import os, sys, django\n"
    "django.setup()\n"
    "from enforcement.services import manifest_builder\n"
    "manifest_builder.IMAGE_ROOT = os.environ['LOKSTEP_E2E_IMAGE_ROOT']\n"
    "from django.core.management import call_command\n"
    "call_command('runserver', '127.0.0.1:' + sys.argv[1], use_reloader=False)\n"
)
SEED_FILE = Path(__file__).with_name("seed_backend.py")


def _fernet_key() -> str:
    return base64.urlsafe_b64encode(os.urandom(32)).decode("ascii")


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@dataclass(frozen=True)
class Seed:
    organization_id: str
    app_id: str
    admin_token: str
    ci_key: str
    licenses: dict[str, str]


class LocalBackend:
    def __init__(self, backend_dir: Path, backend_python: Path, tmp_root: Path):
        self.backend_dir = Path(backend_dir)
        self.backend_python = Path(backend_python)
        tmp_root.mkdir(parents=True, exist_ok=True)
        self.run_dir = Path(tempfile.mkdtemp(prefix="lokstep-e2e-", dir=tmp_root)).resolve()
        self.port = free_port()
        self.origin = f"http://127.0.0.1:{self.port}"
        self.log_path = self.run_dir / "server.log"
        self.keyring_path = self.run_dir / "keyring.json"
        # Where a sealed tree is "mounted" while it is hashed or started (the image's /app).
        self.image_root = self.run_dir / "app"
        self._mounted: Path | None = None
        self._mount_depth = 0
        self._mount_lock = threading.Lock()
        self.process: subprocess.Popen | None = None
        self._log = None
        seed = Ed25519PrivateKey.generate()
        seed_raw = seed.private_bytes(
            serialization.Encoding.Raw,
            serialization.PrivateFormat.Raw,
            serialization.NoEncryption(),
        )
        public_raw = seed.public_key().public_bytes(
            serialization.Encoding.Raw, serialization.PublicFormat.Raw
        )
        self.root_kid = f"e2e-root-{secrets.token_hex(4)}"
        self.root_public_key = base64.b64encode(public_raw).decode("ascii")
        self._env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(self.run_dir),
            "LANG": "C.UTF-8",
            "PYTHONUNBUFFERED": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
            "DJANGO_SETTINGS_MODULE": "configuration.e2e_settings",
            "SECRET_KEY": secrets.token_urlsafe(48),
            "LOKSTEP_ROOT_SIGNING_KEY": base64.b64encode(seed_raw).decode("ascii"),
            "LOKSTEP_ROOT_KID": self.root_kid,
            "ENFORCEMENT_KEYS": _fernet_key(),
            "LOKNOTIFY_ENCRYPTION_KEY": _fernet_key(),
            "ENFORCEMENT_RUNTIME_API_BASE_URL": self.origin,
            "LOKSTEP_E2E_DB": str(self.run_dir / "db.sqlite3"),
            "JWT_ACCESS_TOKEN_MINUTES": "180",
            "LOKSTEP_E2E_IMAGE_ROOT": str(self.image_root),
        }
        self.seed: Seed | None = None

    # --- process control -------------------------------------------------------------------

    def _manage(self, *args: str, timeout: float = 300) -> subprocess.CompletedProcess:
        return subprocess.run(
            [str(self.backend_python), "manage.py", *args],
            cwd=self.backend_dir,
            env=self._env,
            capture_output=True,
            text=True,
            timeout=timeout,
        )

    def migrate(self) -> None:
        done = self._manage("migrate", "--noinput")
        if done.returncode != 0:
            raise RuntimeError(f"migrate failed:\n{done.stdout[-4000:]}\n{done.stderr[-4000:]}")

    def start(self, timeout: float = 60) -> None:
        if self.process is not None and self.process.poll() is None:
            return
        self._log = open(self.log_path, "a", encoding="utf-8")
        self._log.write(f"\n===== e2e: starting server on {self.origin} =====\n")
        self._log.flush()
        self.process = subprocess.Popen(
            [str(self.backend_python), "-c", SERVER_LAUNCHER, str(self.port)],
            cwd=self.backend_dir,
            env=self._env,
            stdout=self._log,
            stderr=subprocess.STDOUT,
        )
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(f"the server exited early:\n{self.log_tail()}")
            try:
                httpx.get(self.origin + "/api/v1/runtime/versions/check/", timeout=2)
                return
            except httpx.HTTPError:
                time.sleep(0.3)
        self.stop()
        raise RuntimeError(f"the server did not answer within {timeout}s:\n{self.log_tail()}")

    def stop(self) -> None:
        """Stop the server this object started (its PID only); a no-op when it is not running."""
        process, self.process = self.process, None
        if process is not None and process.poll() is None:
            process.send_signal(signal.SIGTERM)
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=15)
        if self._log is not None:
            self._log.write("===== e2e: server stopped =====\n")
            self._log.close()
            self._log = None
        # Wait until the port refuses connections, so "LokSTEP unreachable" is real.
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", self.port), timeout=0.2):
                    time.sleep(0.1)
            except OSError:
                return

    @property
    def running(self) -> bool:
        return self.process is not None and self.process.poll() is None

    def cleanup(self, keep: bool = False) -> None:
        self.stop()
        if not keep:
            shutil.rmtree(self.run_dir, ignore_errors=True)

    # --- the image root ----------------------------------------------------------------------

    @contextmanager
    def mounted(self, tree: Path):
        """
        Make ``tree`` the image root (``<run_dir>/app``) inside the block, by renaming it there
        and back: one sealed tree at a time, like one image per container. Re-entrant for the
        same tree (two replicas of one image).
        """
        tree = Path(tree)
        with self._mount_lock:
            if self._mounted is None:
                os.rename(tree, self.image_root)
                self._mounted = tree
            elif self._mounted != tree:
                raise RuntimeError(f"{self._mounted} is mounted, cannot mount {tree}")
            self._mount_depth += 1
        try:
            yield self.image_root
        finally:
            with self._mount_lock:
                self._mount_depth -= 1
                if self._mount_depth == 0:
                    os.rename(self.image_root, self._mounted)
                    self._mounted = None

    # --- data ------------------------------------------------------------------------------

    def seed_data(self) -> Seed:
        out = self.run_dir / "seed.json"
        code = (
            f"import os; os.environ['E2E_SEED_OUT'] = {str(out)!r}; "
            f"exec(open({str(SEED_FILE)!r}).read())"
        )
        done = self._manage("shell", "-c", code)
        if done.returncode != 0 or not out.exists():
            raise RuntimeError(f"seeding failed:\n{done.stdout[-4000:]}\n{done.stderr[-4000:]}")
        data = json.loads(out.read_text())
        self.seed = Seed(**data)
        self.keyring_path.write_text(
            json.dumps(
                {
                    "roots": [
                        {
                            "kid": self.root_kid,
                            "public_key": self.root_public_key,
                            "environment": "e2e-local",
                            "api_origins": [self.origin],
                        }
                    ]
                }
            )
        )
        return self.seed

    def orm(self, code: str):
        """Run ``code`` in ``manage.py shell``; it must assign ``result`` (JSON-serializable)."""
        wrapped = (
            "import json\n" + code + f"\nprint({JSON_MARKER!r} + json.dumps(result, default=str))\n"
        )
        done = self._manage("shell", "-c", wrapped, timeout=120)
        for line in done.stdout.splitlines():
            if line.startswith(JSON_MARKER):
                return json.loads(line[len(JSON_MARKER) :])
        raise RuntimeError(f"shell query failed:\n{done.stdout[-3000:]}\n{done.stderr[-3000:]}")

    # --- HTTP ------------------------------------------------------------------------------

    def admin(self, method: str, path: str, body: dict | None = None) -> httpx.Response:
        assert self.seed is not None
        url = (
            f"{self.origin}/api/v1/admin/organizations/{self.seed.organization_id}"
            f"/apps/{self.seed.app_id}/{path.lstrip('/')}"
        )
        return httpx.request(
            method,
            url,
            json=body,
            headers={"Authorization": f"Bearer {self.seed.admin_token}"},
            timeout=30,
        )

    def log_text(self) -> str:
        if self._log is not None:
            self._log.flush()
        try:
            return self.log_path.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            return ""

    def log_tail(self, lines: int = 60) -> str:
        return "\n".join(self.log_text().splitlines()[-lines:])

    def request_lines(self, path: str) -> list[str]:
        """The server's access-log lines for ``path`` (runserver logs one line per request)."""
        lines = self.log_text().splitlines()
        return [line for line in lines if f" {path}" in line and "HTTP/1" in line]

    def all_request_lines(self) -> list[str]:
        return [line for line in self.log_text().splitlines() if '"' in line and "HTTP/1" in line]
