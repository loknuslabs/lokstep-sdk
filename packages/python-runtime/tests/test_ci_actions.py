"""The composite actions under .github/actions: required keys and no shell injection."""

import re
from pathlib import Path

import pytest

ACTIONS_DIR = Path(__file__).resolve().parents[3] / ".github" / "actions"
NAMES = ["prepare", "hash", "finalize", "register", "abandon"]
INPUT_EXPR = re.compile(r"\$\{\{[^}]*\b(inputs|github\.event|github\.head_ref)\b[^}]*\}\}")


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
        assert not INPUT_EXPR.search(block), f"{name}: untrusted expression inside run:"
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
