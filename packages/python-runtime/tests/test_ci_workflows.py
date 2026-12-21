"""The reusable workflows under .github/workflows/lokstep-*.yml: structure and injection safety."""

import re
import subprocess
from pathlib import Path

import pytest

from tests.test_ci_actions import run_blocks

yaml = pytest.importorskip("yaml")

WORKFLOWS_DIR = Path(__file__).resolve().parents[3] / ".github" / "workflows"
NAMES = ["lokstep-docker-build.yml", "lokstep-promote.yml"]
ALLOWED_PERMISSIONS = {"id-token": "write", "contents": "read", "packages": "write"}
PIN = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
OWN_ACTION = re.compile(
    r"^loknuslabs/lokstep-sdk/\.github/(actions|workflows)/[\w.-]+(\.yml)?@ci-v1$"
)


def load(name):
    return yaml.safe_load((WORKFLOWS_DIR / name).read_text())


def all_steps(data):
    for job in data["jobs"].values():
        yield from job.get("steps", [])


@pytest.mark.parametrize("name", NAMES)
def test_no_expressions_in_run_blocks(name):
    blocks = run_blocks((WORKFLOWS_DIR / name).read_text())
    for block in blocks:
        assert "${{" not in block
        assert "set -euo pipefail" in block


@pytest.mark.parametrize("name", NAMES)
def test_third_party_actions_pinned_and_no_pull_request_target(name):
    text = (WORKFLOWS_DIR / name).read_text()
    assert "pull_request_target" not in text
    data = load(name)
    uses = [s["uses"] for s in all_steps(data) if "uses" in s]
    uses += [j["uses"] for j in data["jobs"].values() if "uses" in j]
    for ref in uses:
        assert PIN.match(ref) or OWN_ACTION.match(ref), ref
    for line in text.splitlines():
        if re.search(r"\buses:\s", line) and PIN.search(line.split("uses:")[1].strip().split()[0]):
            assert re.search(r"# v\d+(\.\d+)*\s*$", line), f"missing version comment: {line}"


@pytest.mark.parametrize("name", NAMES)
def test_permissions_are_exactly_the_three(name):
    data = load(name)
    assert data["permissions"] == ALLOWED_PERMISSIONS
    for job in data["jobs"].values():
        assert set(job.get("permissions", {}).items()) <= set(ALLOWED_PERMISSIONS.items())


@pytest.mark.parametrize("name", NAMES)
def test_no_secret_is_echoed_or_passed_on_argv(name):
    text = (WORKFLOWS_DIR / name).read_text()
    for block in run_blocks(text):
        assert "secrets." not in block
        assert not re.search(r"docker login[^\n]*(-p |--password )", block)
        assert "set -x" not in block
    assert "--password-stdin" in text or name == "lokstep-promote.yml"


def test_docker_build_interface():
    data = load("lokstep-docker-build.yml")
    call = data[True]["workflow_call"]
    assert {"app_id", "version", "channel", "component", "context", "dockerfile", "target"} <= set(
        call["inputs"]
    )
    assert {"platforms", "image", "registry", "api_url", "verify"} <= set(call["inputs"])
    assert call["inputs"]["verify"]["default"] is False
    assert set(call["secrets"]) == {"registry_password", "lokstep_ci_key"}
    assert set(call["outputs"]) == {"build_ids", "image_index_digest"}
    assert list(data[True]) == ["workflow_call"]


def test_docker_build_flow_is_hash_in_image_then_seal_then_verify_then_push():
    text = re.sub(r"\\\n\s+", " ", (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text())
    text = re.sub(r"\s+", " ", text)
    order = [
        "actions/prepare@ci-v1",
        "--target",
        "-I -m lokstep_runtime hash --config /app/lokstep.toml",
        "actions/finalize@ci-v1",
        "COPY lokstep/ /app/lokstep/",
        "-I -m lokstep_runtime verify --dir /app/lokstep --config /app/lokstep.toml"
        " --offline-integrity",
        "docker push",
        "imagetools create",
        "actions/register@ci-v1",
    ]
    positions = [text.index(item) for item in order]
    assert positions == sorted(positions)
    assert text.count("--network none") == 2
    assert "pip install" not in text


def test_abandon_covers_every_architecture():
    data = load("lokstep-docker-build.yml")
    jobs = data["jobs"]
    abandon_steps = [
        s for s in jobs["build"]["steps"] if str(s.get("uses", "")).endswith("abandon@ci-v1")
    ]
    assert len(abandon_steps) == 1 and "failure()" in abandon_steps[0]["if"]
    # the follow-up job runs per architecture (same matrix) after any failure or cancel
    assert jobs["abandon"]["strategy"]["matrix"] == jobs["register"]["strategy"]["matrix"]
    assert "failure" in jobs["abandon"]["if"] and "cancelled" in jobs["abandon"]["if"]
    assert set(jobs["abandon"]["needs"]) == {"plan", "build", "index", "register"}
    assert any(str(s.get("uses", "")).endswith("abandon@ci-v1") for s in jobs["abandon"]["steps"])


def test_register_uses_per_arch_digest_and_index_digest():
    jobs = load("lokstep-docker-build.yml")["jobs"]
    step = next(
        s for s in jobs["register"]["steps"] if str(s.get("uses", "")).endswith("register@ci-v1")
    )
    assert "steps.digest.outputs.digest" in step["with"]["image_digest"]
    assert "needs.index.outputs.image_index_digest" in step["with"]["image_index_digest"]
    assert "steps.digest.outputs.build_id" in step["with"]["build_id"]


def test_promote_interface():
    data = load("lokstep-promote.yml")
    on = data[True]
    assert set(on) == {"workflow_call", "workflow_dispatch"}
    assert {"tag", "channel", "promoted_from"} <= set(on["workflow_dispatch"]["inputs"])
    assert on["workflow_dispatch"]["inputs"].keys() == on["workflow_call"]["inputs"].keys()
    build = data["jobs"]["build"]
    assert build["uses"].endswith("lokstep-docker-build.yml@ci-v1")
    assert build["with"]["ref"] == "refs/tags/${{ inputs.tag }}"
    assert "inputs.promoted_from" in build["with"]["promoted_from"]


def test_embedded_shell_parses():
    for name in NAMES:
        for block in run_blocks((WORKFLOWS_DIR / name).read_text()):
            # replace here-doc python bodies by running bash -n on the whole block
            subprocess.run(["bash", "-n"], input=block, text=True, check=True)
