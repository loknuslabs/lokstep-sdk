"""The composite actions under .github/actions: required keys and no shell injection."""

import os
import re
import subprocess
from pathlib import Path

import pytest

ACTIONS_DIR = Path(__file__).resolve().parents[3] / ".github" / "actions"
NAMES = ["prepare", "hash", "finalize", "register", "abandon", "build-json"]


def run_blocks(text: str) -> list[str]:
    """Raw ``run:`` block bodies, found by indentation (works without PyYAML)."""
    lines, blocks, i = text.splitlines(), [], 0
    while i < len(lines):
        match = re.match(r"^(\s*)(?:- )?run:\s*(.*)$", lines[i])
        if not match:
            i += 1
            continue
        indent, rest = len(match.group(1)), match.group(2)
        body = [rest] if rest and rest not in ("|", ">", "|-", ">-") else []
        i += 1
        while i < len(lines) and (
            not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent
        ):
            body.append(lines[i])
            i += 1
        blocks.append("\n".join(body))
    return blocks


@pytest.mark.parametrize("name", NAMES)
def test_no_input_expressions_in_run_blocks(name):
    text = (ACTIONS_DIR / name / "action.yml").read_text()
    blocks = run_blocks(text)
    assert blocks, "action has no run step"
    for block in blocks:
        assert "${{" not in block, f"{name}: a ${{{{ }}}} expression inside run:"
        assert "set -euo pipefail" in block


@pytest.mark.parametrize("name", NAMES)
def test_action_structure(name):
    yaml = pytest.importorskip("yaml")
    data = yaml.safe_load((ACTIONS_DIR / name / "action.yml").read_text())
    assert data["name"] and data["description"]
    assert data["runs"]["using"] == "composite"
    for step in data["runs"]["steps"]:
        if "run" in step:
            assert step["shell"] == "bash"
        assert "run" in step or "uses" in step
    for spec in data.get("inputs", {}).values():
        assert "description" in spec
    for spec in data.get("outputs", {}).values():
        assert "description" in spec and "value" in spec


def test_outputs_contract():
    yaml = pytest.importorskip("yaml")
    prepare = yaml.safe_load((ACTIONS_DIR / "prepare" / "action.yml").read_text())
    assert {"build_id", "manifest_dir", "runtime_manifest_sha256"} <= set(prepare["outputs"])


@pytest.mark.parametrize("name", ["prepare", "finalize", "register", "abandon"])
def test_actions_mint_a_fresh_token_per_call(name):
    text = (ACTIONS_DIR / name / "action.yml").read_text()
    assert "scripts/mint-oidc-token.sh" in text
    assert "AUDIENCE:" in text


def test_mint_script_masks_and_never_echoes_the_token():
    script = (ACTIONS_DIR / "scripts" / "mint-oidc-token.sh").read_text()
    assert "::add-mask::" in script
    assert "set -euo pipefail" in script
    assert "ACTIONS_ID_TOKEN_REQUEST_URL" in script and "audience=" in script
    # the only place the token value is written to stdout is the add-mask command
    assert [ln for ln in script.splitlines() if "echo" in ln and "${token}" in ln] == [
        'echo "::add-mask::${token}"'
    ]


SCRIPTS = ACTIONS_DIR / "scripts"
SECRET_ENV = {"LOKSTEP_CI_KEY", "ACTIONS_ID_TOKEN_REQUEST_TOKEN"}


@pytest.mark.parametrize("name", NAMES)
def test_install_step_has_no_secrets_and_precedes_the_call(name):
    yaml = pytest.importorskip("yaml")
    steps = yaml.safe_load((ACTIONS_DIR / name / "action.yml").read_text())["runs"]["steps"]
    assert steps[0]["id"] == "install"
    assert set(steps[0]["env"]) == {"ACTION_PATH"}
    assert "pip install" not in str(steps[1:])
    for step in steps[1:]:
        assert "install-runtime.sh" not in step["run"]


@pytest.mark.parametrize("name", ["prepare", "finalize", "register", "abandon"])
def test_trap_is_installed_before_minting(name):
    text = (ACTIONS_DIR / name / "action.yml").read_text()
    assert text.index("trap 'rm -f \"$token_file\"' EXIT") < text.index("mint-oidc-token.sh")


def test_scripts_parse_and_never_put_secrets_on_argv():
    for script in SCRIPTS.glob("*.sh"):
        subprocess.run(["bash", "-n", str(script)], check=True)
    mint = (SCRIPTS / "mint-oidc-token.sh").read_text()
    assert "--config -" in mint
    assert "bearer ${ACTIONS_ID_TOKEN_REQUEST_TOKEN}" not in mint.replace("%s", "")
    assert "curl" in mint and '-H "Authorization' not in mint


def run_install(tmp_path, scripts_dir, **env_extra):
    env = {
        "PATH": os.environ["PATH"],
        "RUNNER_TEMP": str(tmp_path),
        "LOKSTEP_INSTALL_DRY_RUN": "1",
        **env_extra,
    }
    result = subprocess.run(
        ["bash", str(scripts_dir / "install-runtime.sh")],
        env=env, capture_output=True, text=True, check=True,
    )  # fmt: skip
    venv, decision = result.stdout.split()
    return venv, decision


def test_pypi_install_mode_is_refused(tmp_path):
    env = {"PATH": os.environ["PATH"], "RUNNER_TEMP": str(tmp_path), "RUNTIME_VERSION": "9.9.9"}
    result = subprocess.run(
        ["bash", str(SCRIPTS / "install-runtime.sh")], env=env, capture_output=True, text=True
    )  # fmt: skip
    assert result.returncode == 1 and "RUNTIME_VERSION is no longer supported" in result.stderr
    assert "pip" not in result.stdout + result.stderr.replace("RUNTIME_VERSION", "")


def test_venv_is_keyed_on_version_and_action_location(tmp_path):
    base, _ = run_install(tmp_path, SCRIPTS)
    assert run_install(tmp_path, SCRIPTS)[0] == base
    # the same action checked out at another ref lives in another directory
    copy = tmp_path / "ref2" / ".github" / "actions" / "scripts"
    copy.mkdir(parents=True)
    for file in SCRIPTS.iterdir():
        (copy / file.name).write_bytes(file.read_bytes())
    pkg = tmp_path / "ref2" / "packages" / "python-runtime"
    pkg.mkdir(parents=True)
    (pkg / "pyproject.toml").write_bytes(
        (SCRIPTS.parents[2] / "packages" / "python-runtime" / "pyproject.toml").read_bytes()
    )
    assert run_install(tmp_path, copy)[0] != base


def test_existing_venv_is_reused_only_when_the_version_matches(tmp_path):
    venv, decision = run_install(tmp_path, SCRIPTS)
    assert decision == "install"
    fake = Path(venv) / "bin" / "lokstep-runtime"
    fake.parent.mkdir(parents=True)
    fake.write_text("#!/bin/sh\necho 'lokstep-runtime 0.0.1'\n")
    fake.chmod(0o755)
    assert run_install(tmp_path, SCRIPTS)[1] == "install"  # wrong version: rebuild
    pyproject = (SCRIPTS.parents[2] / "packages" / "python-runtime" / "pyproject.toml").read_text()
    version = re.search(r'^version = "([^"]+)"', pyproject, re.M).group(1)
    fake.write_text(f"#!/bin/sh\necho 'lokstep-runtime {version}'\n")
    assert run_install(tmp_path, SCRIPTS)[1] == "reuse"


def test_lock_file_is_fully_hashed():
    text = (SCRIPTS / "runtime-requirements.txt").read_text()
    pins = re.findall(r"^([A-Za-z0-9_.-]+)==\S+ \\$", text, re.M)
    assert {"cryptography", "httpx", "setuptools", "wheel", "cffi"} <= set(pins)
    for block in re.split(r"\n(?=[A-Za-z0-9_.-]+==)", text.split("\n#\n")[-1]):
        if "==" in block:
            assert "--hash=sha256:" in block, block[:40]


def test_set_output_refuses_line_breaks(tmp_path):
    out = tmp_path / "out"
    env = {"PATH": os.environ["PATH"], "GITHUB_OUTPUT": str(out)}
    ok = subprocess.run(["bash", str(SCRIPTS / "set-output.sh"), "a", "b"], env=env)
    assert ok.returncode == 0 and out.read_text() == "a=b\n"
    bad = subprocess.run(["bash", str(SCRIPTS / "set-output.sh"), "a", "b\nc=d"], env=env)
    assert bad.returncode != 0 and out.read_text() == "a=b\n"


def test_install_runs_without_the_oidc_request_credentials(tmp_path):
    """R42: GitHub injects these into every step when id-token: write is set."""
    env = {
        "PATH": os.environ["PATH"],
        "RUNNER_TEMP": str(tmp_path),
        "LOKSTEP_INSTALL_DEBUG_ENV": "1",
        "ACTIONS_ID_TOKEN_REQUEST_TOKEN": "tok-secret",
        "ACTIONS_ID_TOKEN_REQUEST_URL": "https://example.invalid/token",
    }
    result = subprocess.run(
        ["bash", str(SCRIPTS / "install-runtime.sh")],
        env=env, capture_output=True, text=True, check=True,
    )  # fmt: skip
    assert result.stdout.split() == ["token=unset", "url=unset"]
    assert "tok-secret" not in result.stdout + result.stderr
    script = (SCRIPTS / "install-runtime.sh").read_text()
    assert "env -u ACTIONS_ID_TOKEN_REQUEST_TOKEN -u ACTIONS_ID_TOKEN_REQUEST_URL" in script


def run_action(tmp_path, name, **inputs):
    """Run an action's last step with a fake CLI; returns the arguments the CLI was called with."""
    fake = tmp_path / "bin" / "lokstep-runtime"
    fake.parent.mkdir()
    fake.write_text(
        '#!/bin/sh\nprintf "%s\\n" "$@" > "$ARGV_FILE"\n'
        "echo build_id=b1; echo runtime_manifest_sha256=r1; echo checksum_manifest_sha256=c1\n"
    )
    fake.chmod(0o755)
    (tmp_path / "manifest").mkdir()
    script = run_blocks((ACTIONS_DIR / name / "action.yml").read_text())[-1]
    env = {
        "PATH": os.environ["PATH"],
        "ACTION_PATH": str(ACTIONS_DIR / name),
        "BIN": str(fake.parent),
        "RUNNER_TEMP": str(tmp_path),
        "GITHUB_OUTPUT": str(tmp_path / "output"),
        "ARGV_FILE": str(tmp_path / "argv"),
        **inputs,
    }
    result = subprocess.run(["bash", "-c", script], env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return (tmp_path / "argv").read_text().splitlines()


REGISTER = {
    "API_URL": "https://api.example",
    "BUILD_ID": "b1",
    "RELEASE_LINK": "https://x.test/r",
} | {
    name: ""
    for name in (
        "IMAGE_REPOSITORY",
        "IMAGE_DIGEST",
        "IMAGE_INDEX_DIGEST",
        "ARTIFACT_SHA256",
        "DOWNLOAD_LINKS",
        "RELEASE_NOTES_FILE",
    )
}


def test_register_action_passes_an_artifact_and_every_link(tmp_path):
    links = "https://x.test/a b.dmg\n\n  https://x.test/app.zip\n"
    argv = run_action(
        tmp_path, "register", **REGISTER | {"ARTIFACT_SHA256": "sha256:ab", "DOWNLOAD_LINKS": links}
    )
    assert argv[argv.index("--artifact-sha256") + 1] == "sha256:ab"
    given = [argv[i + 1] for i, arg in enumerate(argv) if arg == "--download-link"]
    assert given == ["https://x.test/a b.dmg", "https://x.test/app.zip"]
    assert not [arg for arg in argv if arg.startswith("--image")]


def test_register_action_passes_an_image_as_before(tmp_path):
    image = {"IMAGE_REPOSITORY": "ghcr.io/org/app", "IMAGE_DIGEST": "sha256:aa"}
    argv = run_action(tmp_path, "register", **REGISTER | image)
    assert argv == [
        "register", "--api", "https://api.example", "--build-id", "b1", "--release-link", "https://x.test/r",
        "--image-repository", "ghcr.io/org/app", "--image-digest", "sha256:aa",
    ]  # fmt: skip


# With a CI key there is no OIDC token file, so no optional argument is left. Bash 3.2 (macOS) then
# failed with "extra[@]: unbound variable".
@pytest.mark.parametrize(
    ("name", "inputs"),
    [
        ("abandon", {"REASON": ""}),
        ("finalize", {"APP_ID": "a", "FILES": "f", "MANIFEST_DIR": "manifest", "VERIFY": "true"}),
        (
            "prepare",
            {"APP_ID": "a", "VERSION": "1", "CHANNEL": "dev", "DISTRIBUTION": "electron",
             "PLATFORM": "macos_silicon", "ARCHITECTURE": "arm64", "COMPONENT": "client",
             "PROMOTED_FROM": "", "OUT_DIR": "manifest", "VERIFY": "true"},
        ),
    ],
)  # fmt: skip
def test_actions_run_without_optional_arguments(tmp_path, name, inputs, monkeypatch):
    monkeypatch.chdir(tmp_path)
    argv = run_action(tmp_path, name, API_URL="https://api.example", BUILD_ID="b1", **inputs)
    assert argv[0] == name and "" not in argv


def test_build_json_action(tmp_path):
    argv = run_action(
        tmp_path, "build-json", API_URL="https://api.example", MANIFEST_DIR="lokstep",
        CHANNEL="dev", VERSION="1.2.0", OUT_FILE="client/public/lokstep/build.json",
    )  # fmt: skip
    assert argv == [
        "write-build-json", "--api", "https://api.example", "--prepare-out", "lokstep",
        "--channel", "dev", "--version", "1.2.0", "--out", "client/public/lokstep/build.json",
    ]  # fmt: skip
    assert "build_id" in (tmp_path / "output").read_text()
