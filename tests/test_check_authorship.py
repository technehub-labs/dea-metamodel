"""test_check_authorship.py: tests for the authorship gate.

- R1 (Open contribution): any contributor -- human or AI agent/tool --
  may be named in an authorship-bearing field; the value must be
  non-empty (AUT-001).
- R2 (Maintainer review before publication): every authored
  contribution surface must record review by the maintainer,
  Emmanuel A. Otchere (AUT-002).
- AUT-003: unresolved template placeholders are advisory findings
  unless the field opts in with allow_placeholders.

Coverage:
- Registry loads with authorship fields, review fields, maintainers.
- AI agent/tool names pass R1 cleanly (no denylist remains).
- AUT-001 fires on empty authorship values.
- AUT-002 fires on missing/empty/non-maintainer review values.
- AUT-003 fires on unresolved placeholders unless allow_placeholders.
- Live tree contains zero blocking findings after the sweep.
- The --json output envelope is stable.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check_authorship.py"
REGISTRY = ROOT / "reconciliation" / "authorship-fields.yaml"


def _load_module():
    spec = importlib.util.spec_from_file_location("check_authorship_test", SCRIPT)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


MOD = _load_module()


def _run(args: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=ROOT, capture_output=True, text=True, **kwargs,
    )


def test_registry_exists():
    assert REGISTRY.exists(), f"missing authorship registry at {REGISTRY}"


def test_registry_loads_expected_sections():
    fields, review_fields, maintainers = MOD._load_registry()
    assert fields, "registry must register authorship fields"
    assert review_fields, "registry must register review fields (R2)"
    assert MOD.MAINTAINER in maintainers


def test_maintainer_identity_registered():
    _, _, maintainers = MOD._load_registry()
    assert "Emmanuel A. Otchere" in maintainers


def test_agent_names_are_valid_authorship_values():
    """R1: any contributor, including AI agents/tools, is allowed."""
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    for value in ("Coder", "Claude", "GPT-5", "An agent", "eaojnr"):
        f = {"kind": "metadata"}
        findings.clear()
        for k in summary: summary[k] = 0
        MOD._check_authorship("x.md", 1, "**Author**", value, findings, summary, f)
        assert summary["AUT-001"] == 0, f"{value!r} must be a legal author"
        assert summary["AUT-002"] == 0 and summary["AUT-003"] == 0


def test_aut001_fires_on_empty_authorship_value():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_authorship("x.md", 1, "**Author**", "", findings, summary, {})
    assert findings[0]["rule"] == "AUT-001"
    assert summary["AUT-001"] == 1


def test_aut002_fires_on_empty_review_value():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_review("x.md", 1, "**Reviewer**", "", ["Emmanuel A. Otchere"], findings, summary, {})
    assert findings[0]["rule"] == "AUT-002"
    assert summary["AUT-002"] == 1


def test_aut002_fires_on_non_maintainer_review_value():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_review("x.md", 1, "**Reviewer**", "Someone Else", ["Emmanuel A. Otchere"], findings, summary, {})
    assert findings[0]["rule"] == "AUT-002"


def test_maintainer_review_value_passes():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_review("x.md", 1, "**Reviewer**", "Emmanuel A. Otchere", ["Emmanuel A. Otchere"], findings, summary, {})
    assert summary["AUT-002"] == 0 and not findings


def test_aut003_fires_on_unresolved_placeholder():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_authorship("x.md", 1, "**Owner**", "{{OWNER}}", findings, summary, {})
    assert findings[0]["rule"] == "AUT-003"


def test_placeholder_exempt_when_field_opts_in():
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}
    MOD._check_authorship("x.md", 1, "**Owner**", "{{OWNER}}", findings, summary,
                           {"allow_placeholders": True})
    assert not findings and summary["AUT-003"] == 0


def test_live_tree_has_zero_blocking_findings():
    """The main acceptance criterion: after the rule-revision sweep, no
    contribution surface is unattributed or unreviewed."""
    envelope = MOD.evaluate(strict=False)
    assert envelope["gate"] == "AUT-001..003"
    assert envelope["summary"]["AUT-001"] == 0, "unattributed authorship remains"
    assert envelope["summary"]["AUT-002"] == 0, (
        f"contribution surfaces without maintainer review remain: "
        f"{[f['file'] for f in envelope['blocking'][:5]]}"
    )


def test_json_output_envelope_schema_stable():
    out = _run(["--json"])
    assert out.returncode == 0, out.stderr
    envelope = json.loads(out.stdout)
    assert envelope["gate"] == "AUT-001..003"
    assert set(envelope["summary"].keys()) == {"AUT-001", "AUT-002", "AUT-003"}


def test_strict_exits_zero_on_clean_tree():
    out = _run(["--strict"])
    assert out.returncode == 0, out.stdout + out.stderr


def test_self_test_exits_zero():
    out = _run(["--self-test"])
    assert out.returncode == 0, out.stdout + out.stderr
