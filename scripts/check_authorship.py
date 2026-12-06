"""check_authorship.py: enforce the Open-Contribution Authorship and
Maintainer-Review cardinal rules (AUT-001..003).

Two cardinal rules, data-driven from
reconciliation/authorship-fields.yaml:

- R1 (Open contribution): ANY contributor -- human or AI agent/tool --
  may be named in any authorship-bearing field. There is no allowlist and
  no denylist of identities on authorship values. Attribution is
  mandatory: once an authorship-bearing field is present, its value must
  be non-empty (AUT-001, blocking).

- R2 (Maintainer review before publication): Emmanuel A. Otchere is the
  maintainer and reviewer of all contributions in every technehub-labs/*
  repository. No contribution is published without his recorded review:
  every review-bearing field must be present in every contribution
  surface that carries authorship, and its value must match a
  registered maintainer identity (AUT-002, blocking).

- AUT-003 (advisory; blocking under --strict): a published value must
  not be an unresolved template placeholder unless the field opts in
  with `allow_placeholders: true`.

Registry format (reconciliation/authorship-fields.yaml):

    fields:            # authorship-bearing fields (R1; any contributor)
      - path: "**Owner**"
        file_glob: "change-requests/CR-*.md"
        kind: "metadata"
    review_fields:     # maintainer-review fields (R2)
      - path: "**Reviewer**"
        file_glob: "change-requests/CR-*.md"
        kind: "metadata"
    maintainers:       # identities that satisfy R2 review fields
      - "Emmanuel A. Otchere"

Adding a new field here is a CR-level change; do not edit casually.

Run: python3 scripts/check_authorship.py [--strict] [--json]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "reconciliation" / "authorship-fields.yaml"

# Directory trees the glob walker must never enter, whatever the glob
# shape. `.git` is VCS internal; `.metaframework` is the upstream copy
# that CI checks out, which is a vendored duplicate of the gate and its
# own corpus, not this repository's contribution surface.
_EXCLUDED_DIRS = frozenset({".git", ".metaframework"})

# An unresolved template substitution, e.g. `{{OWNER}}` or `{% set x %}`.
# A field carrying `allow_placeholders: true` may hold one of these
# without tripping AUT-003, because it is a slot rather than a
# published authorship or review claim.
PLACEHOLDER_RE = re.compile(r"\{\{[^}]*\}\}|\{%[^%]*%\}")

MAINTAINER = "Emmanuel A. Otchere"


def _strip_comment(line: str) -> str:
    """Strip a trailing ``# ...`` comment from a YAML-ish value line."""
    in_quote = False
    quote = ""
    for i, ch in enumerate(line):
        if in_quote:
            if ch == quote:
                in_quote = False
        else:
            if ch in ('"', "'"):
                in_quote = True
                quote = ch
            elif ch == "#":
                return line[:i].rstrip()
    return line


def _load_registry():
    """Load the authorship-field registry.

    Kept simple: pure text parse of ``key: value`` lines; no PyYAML
    dependency, since the file is small and stable. Legacy sections
    (``allowlist:``, ``denylist:``) are tolerated but ignored: the
    revised rule places no identity constraints on authorship values.
    """
    if not REGISTRY_PATH.exists():
        sys.stderr.write(f"authorship registry not found: {REGISTRY_PATH}\n")
        sys.exit(2)
    text = REGISTRY_PATH.read_text()
    fields: list[dict] = []
    review_fields: list[dict] = []
    maintainers: list[str] = []
    section = None
    current_field: dict | None = None

    def _target() -> list[dict]:
        return fields if section == "fields" else review_fields

    for raw in text.splitlines():
        line = _strip_comment(raw).rstrip()
        if not line:
            continue
        if line.startswith("fields:"):
            section = "fields"
            continue
        if line.startswith("review_fields:"):
            section = "review_fields"
            current_field = None
            continue
        if line.startswith("maintainers:"):
            section = "maintainers"
            current_field = None
            continue
        if line.startswith("allowlist:") or line.startswith("denylist:"):
            # Legacy CR-BP-118 sections: tolerated during migration,
            # ignored by the revised rule.
            section = "legacy"
            current_field = None
            continue
        if section == "maintainers":
            v = line.lstrip("- ").strip().strip('"').strip("'")
            if v:
                maintainers.append(v)
        elif section in ("fields", "review_fields"):
            if line.lstrip().startswith("- path:"):
                _p = line.split(":", 1)[1].strip().strip('"').strip("'")
                # Normalise bold-with-colon paths ("**Author:**" -> "**Author**").
                if _p.startswith("**") and _p.endswith(":"):
                    _p = _p.rstrip(":")
                current_field = {
                    "path": _p,
                    "file_glob": "",
                    "kind": "metadata",
                }
                _target().append(current_field)
            elif current_field is not None and line.lstrip().startswith("file_glob:"):
                current_field["file_glob"] = (
                    line.split(":", 1)[1].strip().strip('"').strip("'")
                )
            elif current_field is not None and line.lstrip().startswith("kind:"):
                current_field["kind"] = (
                    line.split(":", 1)[1].strip().strip('"').strip("'")
                )
            elif current_field is not None and line.lstrip().startswith("prefix_match:"):
                v = line.split(":", 1)[1].strip().lower()
                current_field["prefix_match"] = v in ("true", "yes", "1")
            elif current_field is not None and line.lstrip().startswith("name_part:"):
                v = line.split(":", 1)[1].strip().lower()
                current_field["name_part"] = v in ("true", "yes", "1")
            elif current_field is not None and line.lstrip().startswith("allow_placeholders:"):
                v = line.split(":", 1)[1].strip().lower()
                current_field["allow_placeholders"] = v in ("true", "yes", "1")
    if not maintainers:
        # Registry predates the revision: the maintainer is stable.
        maintainers = [MAINTAINER]
    return fields, review_fields, maintainers


def _iter_files(glob: str):
    """Yield absolute paths matching a registered glob.

    The glob shape comes from the registry and is a relative path under
    the repo (e.g. ``README.md``, ``change-requests/CR-*.md`` or
    ``entities/v1-alpha/**/processes-*.yaml``). The walk starts at the
    literal path prefix of the glob and never crosses into vendored or
    internal trees (``.git``, ``.metaframework``).
    """
    wildcard = re.search(r"[?*]", glob)
    if wildcard:
        prefix = glob[: wildcard.start()]
    else:
        prefix = glob
    if not prefix.endswith("/") and prefix != "":
        head, sep, _tail = prefix.rpartition("/")
        prefix = (head + "/") if sep else ""
    base = REPO_ROOT / prefix.rstrip("/") if prefix.rstrip("/") else REPO_ROOT
    if not base.is_dir():
        return
    rel_glob = glob[len(prefix):] if prefix and glob.startswith(prefix) else glob
    if not rel_glob:
        rel_glob = Path(glob).name
    for p in base.rglob(rel_glob):
        if not p.is_file():
            continue
        if any(part in _EXCLUDED_DIRS for part in p.parts):
            continue
        yield p


def _extract_value(line: str, field_path: str) -> str | None:
    """Extract the value of a registered field from a single line.

    Field shapes:
      - ``**Owner**: <value>``  -> markdown CR metadata
      - ``| **Author** | <value> |`` -> markdown CR metadata (table row)
      - ``audit.author: <value>`` -> YAML (any leading whitespace)
    """
    stripped = line.strip()
    key = field_path
    if key.startswith("**") and key.endswith("**"):
        prefix = f"{key}:"
        if stripped.startswith(prefix):
            return stripped[len(prefix):].strip()
        # Table row shape: | **Owner** | value |
        m = re.match(r"^\|\s*\**([^|*]+?)\**\s*\|\s*(.*?)\s*\|$", stripped)
        if m and f"**{m.group(1).strip()}**" == key:
            return m.group(2).strip()
    else:
        # Dotted registry paths ("audit.author") address YAML keys by
        # their last segment ("author:"); bare keys match as-is.
        ykey = key.split(".")[-1]
        prefix = f"{ykey}:"
        candidate = stripped
        while candidate.startswith("- "):
            candidate = candidate[2:].lstrip()
        if candidate.startswith(prefix):
            return candidate[len(prefix):].strip()
    return None


def _extract_citation_value(text: str, field_path: str) -> list[tuple[int, str]]:
    """For CITATION.cff fields like ``authors[].name`` -- extract every line
    whose key matches the dotted path, returning (line_no, value) tuples.
    """
    out: list[tuple[int, str]] = []
    key = field_path.replace("[]", "").split(".")[-1]
    for i, line in enumerate(text.splitlines(), 1):
        candidate = line.lstrip()
        while candidate.startswith("- "):
            candidate = candidate[2:].lstrip()
        if candidate.startswith(f"{key}:"):
            value = candidate.split(":", 1)[1].strip().strip('"').strip("'")
            out.append((i, value))
    return out


def _name_part_ok(value: str, identities: list) -> bool:
    """True when `value` is a word-aligned prefix or suffix of an identity.

    CITATION-style metadata splits a personal name across two fields
    (``family-names: Otchere`` / ``given-names: Emmanuel A.``); a field
    carrying `name_part: true` is satisfied by such a part.
    """
    parts = value.split()
    if not parts:
        return False
    for allowed in identities:
        toks = allowed.split()
        n = len(parts)
        if n <= len(toks) and toks[:n] == parts:
            return True
        if toks[-n:] == parts:
            return True
    return False


def _identity_ok(value_clean: str, identities: list, fld: dict) -> bool:
    """R2 check: value must match a registered maintainer identity."""
    if value_clean in identities:
        return True
    if fld.get("prefix_match"):
        for allowed in identities:
            if value_clean.startswith(allowed):
                rest = value_clean[len(allowed):]
                if not rest or rest[0] in (",", ";", ":", "(", " ", ")", "/"):
                    return True
    if fld.get("name_part") and _name_part_ok(value_clean, identities):
        return True
    return False


def evaluate(strict: bool = False) -> dict:
    fields, review_fields, maintainers = _load_registry()
    findings: list[dict] = []
    summary = {"AUT-001": 0, "AUT-002": 0, "AUT-003": 0}

    # Files (relative paths) that carry at least one authorship value:
    # these are the contribution surfaces R2 holds for.
    authored_files: set[str] = set()

    for fld in fields:
        glob = fld["file_glob"]
        path = fld["path"]
        for fpath in _iter_files(glob):
            rel = fpath.relative_to(REPO_ROOT).as_posix()
            text = fpath.read_text()
            if "[]" in path:
                hits = _extract_citation_value(text, path)
                if hits:
                    authored_files.add(rel)
                for lineno, value in hits:
                    _check_authorship(rel, lineno, path, value, findings, summary, fld)
            else:
                for lineno, line in enumerate(text.splitlines(), 1):
                    value = _extract_value(line, path)
                    if value is None:
                        continue
                    authored_files.add(rel)
                    _check_authorship(rel, lineno, path, value, findings, summary, fld)

    for fld in review_fields:
        glob = fld["file_glob"]
        path = fld["path"]
        for fpath in _iter_files(glob):
            rel = fpath.relative_to(REPO_ROOT).as_posix()
            if rel not in authored_files:
                # No authorship claim on this surface: nothing to review.
                continue
            text = fpath.read_text()
            hits: list[tuple[int, str | None]] = []
            if "[]" in path:
                hits = _extract_citation_value(text, path)
            else:
                for lineno, line in enumerate(text.splitlines(), 1):
                    value = _extract_value(line, path)
                    if value is not None:
                        hits.append((lineno, value))
            if not hits:
                # A contribution surface with authorship but no recorded
                # maintainer review: blocking (R2).
                findings.append({
                    "rule": "AUT-002",
                    "file": rel,
                    "line": 1,
                    "field": path,
                    "value": None,
                    "kind": fld.get("kind", "metadata"),
                    "reason": "missing maintainer-review field on an authored contribution surface",
                })
                summary["AUT-002"] += 1
                continue
            for lineno, value in hits:
                _check_review(rel, lineno, path, value, maintainers, findings, summary, fld)

    blocking = [f for f in findings if f["rule"] in ("AUT-001", "AUT-002")]
    advisory = [f for f in findings if f["rule"] == "AUT-003"]
    return {
        "gate": "AUT-001..003",
        "cr": "authorship cardinal rules (R1/R2)",
        "summary": summary,
        "blocking": blocking,
        "advisory": advisory,
        "verdict": "CONFORMANT" if not blocking else "NON-CONFORMANT",
    }


def _check_authorship(rel, lineno, path, value, findings, summary, fld):
    """R1: attribution required; identity open (any contributor, incl. AI)."""
    value_clean = value.strip().strip('"').strip("'").strip()
    if not value_clean:
        findings.append({
            "rule": "AUT-001",
            "file": rel,
            "line": lineno,
            "field": path,
            "value": value,
            "kind": fld.get("kind", "metadata"),
        })
        summary["AUT-001"] += 1
        return
    # AUT-003: an unresolved template slot is not a published claim;
    # fields that ship templates opt in via allow_placeholders.
    if PLACEHOLDER_RE.fullmatch(value_clean) and not fld.get("allow_placeholders"):
        findings.append({
            "rule": "AUT-003",
            "file": rel,
            "line": lineno,
            "field": path,
            "value": value,
            "kind": fld.get("kind", "metadata"),
        })
        summary["AUT-003"] += 1


def _check_review(rel, lineno, path, value, maintainers, findings, summary, fld):
    """R2: maintainer review recorded, and it is the maintainer."""
    value_clean = (value or "").strip().strip('"').strip("'").strip()
    if not value_clean:
        findings.append({
            "rule": "AUT-002",
            "file": rel,
            "line": lineno,
            "field": path,
            "value": value,
            "kind": fld.get("kind", "metadata"),
        })
        summary["AUT-002"] += 1
        return
    if not _identity_ok(value_clean, maintainers, fld):
        findings.append({
            "rule": "AUT-002",
            "file": rel,
            "line": lineno,
            "field": path,
            "value": value,
            "kind": fld.get("kind", "metadata"),
            "reason": f"value is not a registered maintainer ({', '.join(maintainers)})",
        })
        summary["AUT-002"] += 1


def main(argv: list[str]) -> int:
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--strict", action="store_true",
                   help="exit 1 on advisory (AUT-003) findings too")
    p.add_argument("--json", action="store_true", help="emit JSON envelope")
    p.add_argument("--self-test", action="store_true", help="run embedded tests")
    args = p.parse_args(argv[1:])

    if args.self_test:
        return _self_test()

    result = evaluate(strict=args.strict)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Authorship cardinal rules (AUT-001..003): {result['verdict']}")
        print(f"  AUT-001 hits (unattributed authorship): {result['summary']['AUT-001']}")
        print(f"  AUT-002 hits (unreviewed / non-maintainer review): {result['summary']['AUT-002']}")
        print(f"  AUT-003 hits (unresolved placeholders): {result['summary']['AUT-003']}")
        if result["blocking"]:
            print("  Blocking findings:")
            for f in result["blocking"][:20]:
                print(f"    {f['file']}:{f['line']} [{f['field']}] value={f.get('value')!r} {f.get('reason','')}")
        if result["advisory"]:
            print("  Advisory findings:")
            for f in result["advisory"][:10]:
                print(f"    {f['file']}:{f['line']} [{f['field']}] value={f['value']!r}")

    if result["blocking"]:
        return 1
    if args.strict and result["advisory"]:
        return 1
    return 0


def _self_test() -> int:
    """Smoke tests against the live registry."""
    fields, review_fields, maintainers = _load_registry()
    assert fields, "registry loaded with authorship fields"
    assert MAINTAINER in maintainers
    r = evaluate(strict=False)
    assert r["gate"] == "AUT-001..003"
    assert r["verdict"] in ("CONFORMANT", "NON-CONFORMANT")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
