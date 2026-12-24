"""The reusable workflows under .github/workflows/lokstep-*.yml: structure and injection safety."""

import os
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
def test_permissions_come_from_the_caller(name):
    # A called workflow that requests a permission its caller did not grant fails to start, so a
    # top-level `id-token: write` would break the CI key path (a caller without OIDC). Inherit the
    # caller job's permissions instead; jobs may only narrow them to the three allowed ones.
    data = load(name)
    assert "permissions" not in data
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


def test_two_calls_in_one_run_do_not_share_handoff_names():
    # Artifacts belong to the whole run, so names built only from the architecture and attempt let
    # one call read, and abandon, the builds of another (loknuslabs/lokstep-sdk#37).
    jobs = load("lokstep-docker-build.yml")["jobs"]
    assert jobs["plan"]["outputs"]["call_id"] == "${{ steps.call.outputs.call_id }}"
    used = 0
    for job_name, job in jobs.items():
        for step in job["steps"]:
            if not re.match(r"actions/(upload|download)-artifact@", step.get("uses", "")):
                continue
            name = step["with"].get("name") or step["with"]["pattern"]
            assert "${{ needs.plan.outputs.call_id }}" in name, f"{job_name}: {name}"
            assert "plan" in job["needs"], job_name  # otherwise the expression is empty
            used += 1
    assert used == 9
    index = next(s for s in jobs["index"]["steps"] if s.get("id") == "assemble")
    assert index["env"]["CALL_ID"] == "${{ needs.plan.outputs.call_id }}"


def test_call_id_is_different_for_every_call(tmp_path):
    steps = load("lokstep-docker-build.yml")["jobs"]["plan"]["steps"]
    script = next(s for s in steps if s.get("id") == "call")["run"]
    ids = set()
    for n in range(2):
        out = tmp_path / f"out{n}"
        env = {**os.environ, "GITHUB_OUTPUT": str(out)}
        subprocess.run(["bash", "-c", script], env=env, check=True)
        ids.add(re.fullmatch(r"call_id=([0-9a-f]{12})\n", out.read_text()).group(1))
    assert len(ids) == 2


def test_register_uses_per_arch_digest_and_index_digest():
    jobs = load("lokstep-docker-build.yml")["jobs"]
    step = next(
        s for s in jobs["register"]["steps"] if str(s.get("uses", "")).endswith("/register")
    )
    assert "steps.digest.outputs.digest" in step["with"]["image_digest"]
    assert "needs.index.outputs.image_index_digest" in step["with"]["image_index_digest"]
    assert "steps.digest.outputs.build_id" in step["with"]["build_id"]


@pytest.mark.parametrize("notes", ["", 'Fixes `x` and $HOME\n\n- "quoted" item'])
def test_release_notes_reach_register(tmp_path, notes):
    steps = load("lokstep-docker-build.yml")["jobs"]["register"]["steps"]
    write = next(s for s in steps if s.get("id") == "notes")
    assert write["env"] == {"RELEASE_NOTES": "${{ inputs.release_notes }}"}
    result, out = run_step(
        write["run"], {"RELEASE_NOTES": notes, "RUNNER_TEMP": str(tmp_path)}, tmp_path
    )
    assert result.returncode == 0, result.stderr
    file = out.removeprefix("file=").strip()
    if notes:
        assert Path(file).read_text() == notes + "\n"
    else:
        assert file == ""  # the register action leaves the notes out
    register = next(s for s in steps if str(s.get("uses", "")).endswith("/register"))
    assert register["with"]["release_notes_file"] == "${{ steps.notes.outputs.file }}"


def test_promote_interface():
    data = load("lokstep-promote.yml")
    on = data[True]
    assert set(on) == {"workflow_call", "workflow_dispatch"}
    assert {"tag", "channel", "promoted_from"} <= set(on["workflow_dispatch"]["inputs"])
    assert on["workflow_dispatch"]["inputs"].keys() == on["workflow_call"]["inputs"].keys()
    build = data["jobs"]["build"]
    assert OWN_WORKFLOW.match(build["uses"])
    # R54: no ref is passed; the build checks out github.sha, which must be the tag's commit.
    assert "ref" not in build["with"]
    assert "inputs.promoted_from" in build["with"]["promoted_from"]


def test_promote_requires_running_on_the_tag(tmp_path):
    steps = load("lokstep-promote.yml")["jobs"]["check-tag"]["steps"]
    gate = next(s for s in steps if s.get("name") == "Require the run to be on the tag")
    checkout = next(
        i for i, s in enumerate(steps) if str(s.get("uses", "")).startswith("actions/checkout@")
    )
    assert steps.index(gate) < checkout
    assert gate["env"] == {"TAG": "${{ inputs.tag }}", "RUN_REF": "${{ github.ref }}"}
    on_tag = {**os.environ, "TAG": "v1.2.3", "RUN_REF": "refs/tags/v1.2.3"}
    ok = subprocess.run(["bash", "-c", gate["run"]], env=on_tag, capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    for run_ref in ("refs/heads/main", "refs/tags/v1.2.4", "refs/tags/v1.2.3-x", ""):
        refused = subprocess.run(
            ["bash", "-c", gate["run"]], env={**os.environ, "TAG": "v1.2.3", "RUN_REF": run_ref},
            capture_output=True, text=True,
        )  # fmt: skip
        assert refused.returncode == 1 and "run this workflow on the tag" in refused.stdout
    sha_check = next(s for s in steps if s.get("name") == "Check that the tag is this run's commit")
    assert (
        steps.index(sha_check) > checkout
        and sha_check["env"]["EXPECTED_SHA"] == "${{ github.sha }}"
    )


HEREDOC = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_]\w*)\2")


def _run_scripts(name: str):
    """The ``run:`` scripts exactly as GitHub executes them: YAML strips the block indentation."""
    yaml = pytest.importorskip("yaml")
    document = yaml.safe_load((WORKFLOWS_DIR / name).read_text())
    for job_id, job in document["jobs"].items():
        for index, step in enumerate(job.get("steps") or []):
            if "run" in step:
                yield f"{name}:{job_id}:{step.get('name', index)}", step["run"]


def test_embedded_shell_parses():
    for name in NAMES:
        for where, script in _run_scripts(name):
            lines = script.splitlines()
            # bash 3.2 (macOS) accepts a here-document left open at end of input; bash 5 does
            # not. Require every one to close, so the check means the same on every bash.
            for number, line in enumerate(lines):
                for match in HEREDOC.finditer(line):
                    dash, delimiter = match.group(1), match.group(3)
                    # The closing line is the delimiter alone (after tabs only, for <<-).
                    closers = (rest.lstrip("\t") if dash else rest for rest in lines[number + 1 :])
                    unclosed = f"{where}: here-document <<{delimiter} is never closed"
                    assert delimiter in closers, unclosed
            result = subprocess.run(["bash", "-n"], input=script, text=True, capture_output=True)
            assert result.returncode == 0, f"{where}: {result.stderr}"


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
        if name not in ("plan", "tag"):  # tag is gated by index and register
            assert "plan" in job["needs"]
    promote = load("lokstep-promote.yml")["jobs"]["check-tag"]["steps"]
    assert "pull_request_target" in promote[0]["run"]
    version = next(s for s in promote if s.get("id") == "version")
    assert r"[A-Za-z0-9_][A-Za-z0-9_.-]{0,127}" in version["run"]


def test_index_is_read_back_by_a_unique_tag_and_checked_against_the_digests():
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    assert 'unique="lokstep-index-${RUN_ID}-${RUN_ATTEMPT}-${CALL_ID}"' in text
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


def test_no_workflow_or_action_offers_a_pypi_runtime_install():
    # R54 (final review SDK-I2): the runtime comes only from the SDK commit the action runs at.
    for path in [
        *WORKFLOWS_DIR.glob("lokstep-*.yml"),
        *(WORKFLOWS_DIR.parent / "actions").glob("*/action.yml"),
    ]:
        assert "runtime_version" not in path.read_text(), path


def test_promote_passes_the_optional_inputs_through():
    build = load("lokstep-promote.yml")["jobs"]["build"]["with"]
    for key in ("registry_username", "actions_ref", "platforms", "verify", "release_notes"):
        assert build[key] == "${{ inputs." + key + " }}"


def run_step(step_run, env, tmp_path):
    out = tmp_path / "out"
    out.write_text("")
    result = subprocess.run(
        ["bash", "-c", step_run],
        env={"PATH": os.environ["PATH"], "GITHUB_OUTPUT": str(out), **env},
        capture_output=True,
        text=True,
    )
    return result, out.read_text()


PLAN_ENV = {
    "PLATFORMS": '["linux/amd64"]',
    "IMAGE": "o/a",
    "REGISTRY": "ghcr.io",
    "VERSION": "1.0.0",
    "CHANNEL": "dev",
    "CONTEXT": ".",
    "DOCKERFILE": "Dockerfile",
}


def plan_run():
    steps = load("lokstep-docker-build.yml")["jobs"]["plan"]["steps"]
    return next(s for s in steps if s.get("id") == "plan")["run"]


def test_caller_repo_is_checked_out_into_src_and_built_from_there():
    steps = load("lokstep-docker-build.yml")["jobs"]["build"]["steps"]
    app = next(s for s in steps if s.get("with", {}).get("path") == "src")
    # R54: the commit LokSTEP records (the OIDC sha claim), never a caller-chosen ref.
    assert app["with"]["ref"] == "${{ github.sha }}"
    assert "ref" not in load("lokstep-docker-build.yml")[True]["workflow_call"]["inputs"]
    check = steps[steps.index(app) + 1]
    assert check["name"] == "Check that the checkout is the commit LokSTEP records"
    assert check["env"] == {"EXPECTED_SHA": "${{ github.sha }}"}
    assert "git -C src rev-parse HEAD" in check["run"] and "exit 1" in check["run"]
    build = next(s for s in steps if s.get("name") == "Build base image")
    assert '--file "src/${DOCKERFILE}"' in build["run"]
    assert '"src/${CONTEXT}"' in build["run"]


@pytest.mark.parametrize(
    "key,value",
    [
        ("CONTEXT", "../x"),
        ("CONTEXT", "/x"),
        ("CONTEXT", "a/../../x"),
        ("DOCKERFILE", "../Dockerfile"),
        ("DOCKERFILE", "/etc/passwd"),
        ("DOCKERFILE", "a\nb"),
        ("CONTEXT", ""),
    ],
)
def test_plan_rejects_paths_that_escape_the_checkout(tmp_path, key, value):
    result, _ = run_step(plan_run(), {**PLAN_ENV, key: value}, tmp_path)
    assert result.returncode != 0 and "relative paths" in result.stdout + result.stderr


@pytest.mark.parametrize(
    "context,dockerfile", [(".", "Dockerfile"), ("app/sub", "docker/Dockerfile")]
)
def test_plan_accepts_relative_paths(tmp_path, context, dockerfile):
    env = {**PLAN_ENV, "CONTEXT": context, "DOCKERFILE": dockerfile}
    result, out = run_step(plan_run(), env, tmp_path)
    assert result.returncode == 0 and out.startswith("matrix=")


def test_plan_rejects_a_too_long_version_channel(tmp_path):
    env = {**PLAN_ENV, "VERSION": "1" * 127, "CHANNEL": "dev"}
    assert run_step(plan_run(), env, tmp_path)[0].returncode != 0


def test_tag_ref_is_qualified_and_sha_is_not(tmp_path):
    steps = load("lokstep-docker-build.yml")["jobs"]["plan"]["steps"]
    script = next(s for s in steps if s.get("id") == "sdk")["run"]
    result, out = run_step(script, {"ACTIONS_REF": "ci-v1.0.0"}, tmp_path)
    assert out == "sdk_ref=refs/tags/ci-v1.0.0\n", result.stderr
    sha = "a" * 40
    assert run_step(script, {"ACTIONS_REF": sha}, tmp_path)[1] == f"sdk_ref={sha}\n"
    assert run_step(script, {"ACTIONS_REF": "main"}, tmp_path)[0].returncode != 0


def test_human_tag_is_added_only_after_register():
    jobs = load("lokstep-docker-build.yml")["jobs"]
    text = (WORKFLOWS_DIR / "lokstep-docker-build.yml").read_text()
    create = next(
        ln for ln in text.splitlines() if 'imagetools create --tag "${REPO}:${unique}"' in ln
    )
    assert "${human}" not in create and "HUMAN" not in create
    assert set(jobs["tag"]["needs"]) == {"index", "register"}
    run = next(s["run"] for s in jobs["tag"]["steps"] if s.get("name") == "Tag the index")
    assert 'imagetools create --tag "${REPO}:${HUMAN}" "${REPO}@${INDEX}"' in run
