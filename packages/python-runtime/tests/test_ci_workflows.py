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
LOCAL_ACTION = re.compile(r"^\./\.lokstep-sdk/\.github/actions/[\w-]+$")
OWN_WORKFLOW = re.compile(
    r"^loknuslabs/lokstep-sdk/\.github/workflows/lokstep-docker-build\.yml@ci-v\d+\.\d+\.\d+$"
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
    data = load(name)
    # only the refusing guard may mention it; it must never be a trigger
    assert "pull_request_target" not in data[True]
    assert all("pull_request_target" not in str(job.get("if", "")) for job in data["jobs"].values())
    uses = [s["uses"] for s in all_steps(data) if "uses" in s]
    uses += [j["uses"] for j in data["jobs"].values() if "uses" in j]
    for ref in uses:
        assert PIN.match(ref) or LOCAL_ACTION.match(ref) or OWN_WORKFLOW.match(ref), ref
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
        "actions/prepare",
        "--target",
        "-I -m lokstep_runtime hash --config /app/lokstep.toml",
        "actions/finalize",
        "COPY lokstep/ /app/lokstep/",
        "-I -m lokstep_runtime verify --dir /app/lokstep --config /app/lokstep.toml"
        " --offline-integrity",
        "docker push",
        "imagetools create",
        "actions/register",
    ]
    positions = [text.index(item) for item in order]
    assert positions == sorted(positions)
    assert text.count("--network none") == 2
    assert "pip install" not in text


def test_abandon_covers_every_architecture():
    data = load("lokstep-docker-build.yml")
    jobs = data["jobs"]
    abandon_steps = [
        s for s in jobs["build"]["steps"] if str(s.get("uses", "")).endswith("/abandon")
    ]
    assert len(abandon_steps) == 1 and "failure()" in abandon_steps[0]["if"]
    # the follow-up job runs per architecture (same matrix) after any failure or cancel
    assert jobs["abandon"]["strategy"]["matrix"] == jobs["register"]["strategy"]["matrix"]
    assert "failure" in jobs["abandon"]["if"] and "cancelled" in jobs["abandon"]["if"]
    assert set(jobs["abandon"]["needs"]) == {"plan", "build", "index", "register"}
    assert any(str(s.get("uses", "")).endswith("/abandon") for s in jobs["abandon"]["steps"])


def test_register_uses_per_arch_digest_and_index_digest():
    jobs = load("lokstep-docker-build.yml")["jobs"]
    step = next(
        s for s in jobs["register"]["steps"] if str(s.get("uses", "")).endswith("/register")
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
    assert OWN_WORKFLOW.match(build["uses"])
    assert build["with"]["ref"] == "refs/tags/${{ inputs.tag }}"
    assert "inputs.promoted_from" in build["with"]["promoted_from"]


def test_embedded_shell_parses():
    for name in NAMES:
        for block in run_blocks((WORKFLOWS_DIR / name).read_text()):
            # replace here-doc python bodies by running bash -n on the whole block
            subprocess.run(["bash", "-n"], input=block, text=True, check=True)


SDK_REF = "${{ needs.plan.outputs.sdk_ref }}"


def test_own_actions_come_from_a_sha_checkout_after_the_oidc_claim():
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    assert not [ln for ln in text.splitlines() if ".github/actions/" in ln and "@" in ln]
    jobs = load("lokstep-docker-build.yml")["jobs"]
    for name in ("build", "register", "abandon"):
        steps = jobs[name]["steps"]
        checkouts = [
            i
            for i, s in enumerate(steps)
            if str(s.get("uses", "")).startswith("actions/checkout@")
            and s["with"].get("path") == ".lokstep-sdk"
        ]
        assert len(checkouts) == 1, name
        with_ = steps[checkouts[0]]["with"]
        assert with_["repository"] == "loknuslabs/lokstep-sdk"
        assert with_["ref"] == SDK_REF
        assert with_["persist-credentials"] is False
        local = [i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("./")]
        assert local and min(local) > checkouts[0], name
    # the commit comes from the job_workflow_sha claim; the CI-key fallback is an immutable tag
    plan = "\n".join(s.get("run", "") for s in jobs["plan"]["steps"])
    assert "job_workflow_sha" in plan and "::add-mask::" in plan
    assert r"ci-v[0-9]+\.[0-9]+\.[0-9]+" in plan
    assert jobs["plan"]["outputs"]["sdk_ref"].endswith("steps.sdk.outputs.sdk_ref }}")


def test_actions_ref_default_matches_the_promote_tag():
    build = load("lokstep-docker-build.yml")[True]["workflow_call"]["inputs"]
    promote = load("lokstep-promote.yml")
    default = build["actions_ref"]["default"]
    assert re.fullmatch(r"ci-v\d+\.\d+\.\d+", default)
    assert promote["jobs"]["build"]["uses"].endswith("@" + default)
    assert promote[True]["workflow_call"]["inputs"]["actions_ref"]["default"] == default


def test_plan_guards_and_validates_before_anything_is_prepared():
    plan = load("lokstep-docker-build.yml")["jobs"]["plan"]["steps"]
    first = plan[0]
    assert first["env"]["EVENT_NAME"] == "${{ github.event_name }}"
    assert "pull_request.head.repo.fork" in first["env"]["IS_FORK"]
    assert "pull_request_target" in first["run"] and "exit 1" in first["run"]
    body = next(s for s in plan if s.get("id") == "plan")["run"]
    assert r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,127}" in body
    assert "docker.io" in body
    for name, job in load("lokstep-docker-build.yml")["jobs"].items():
        if name != "plan":
            assert "plan" in job["needs"]
    promote = load("lokstep-promote.yml")["jobs"]["check-tag"]["steps"]
    assert "pull_request_target" in promote[0]["run"]
    assert r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,127}" in promote[2]["run"]


def test_index_is_read_back_by_a_unique_tag_and_checked_against_the_digests():
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    assert 'unique="lokstep-index-${RUN_ID}-${RUN_ATTEMPT}"' in text
    assert 'inspect "${REPO}:${unique}"' in text
    assert 'inspect "${REPO}:${VERSION}"' not in text
    assert 'inspect "${REPO}@${index}" --raw' in text
    assert "exactly the per-architecture digests" in text


def test_builds_are_single_manifest():
    text = re.sub(r"\\\n\s+", " ", (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text())
    builds = [ln for ln in text.splitlines() if "docker buildx build" in ln]
    assert len(builds) == 2
    for line in builds:
        assert "--provenance=false" in line and "--sbom=false" in line


def test_seal_check_sees_hidden_entries():
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    assert "find lokstep -mindepth 1" in text
    assert "ls lokstep" not in text


def test_artifacts_are_scoped_to_the_run_attempt_and_abandon_is_not_doubled():
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    for line in text.splitlines():
        if line.strip().startswith(("name: lokstep-", "pattern: lokstep-")):
            assert "github.run_attempt" in line, line
    jobs = load("lokstep-docker-build.yml")["jobs"]
    marker = [s for s in jobs["build"]["steps"] if "lokstep-abandoned-" in str(s.get("with", ""))]
    assert marker and "steps.abandon.outcome == 'success'" in marker[0]["if"]
    read = next(s for s in jobs["abandon"]["steps"] if s.get("id") == "read")
    assert "steps.abandoned.outcome != 'success'" in read["if"]


def test_promote_passes_the_optional_inputs_through():
    build = load("lokstep-promote.yml")["jobs"]["build"]["with"]
    for key in ("registry_username", "runtime_version", "actions_ref", "platforms", "verify"):
        assert build[key] == "${{ inputs." + key + " }}"
