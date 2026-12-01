# Cardinal Rules

Pinned governance rules that the conformance gate cannot silently relax.

## R1. Open-contribution cardinal rule

Any contributor - human or AI agent/tool - may be recorded in any
authorship-bearing field in every artifact of every `technehub-labs/*`
repository. There is no allowlist and no denylist of contributor
identities on authorship values. Attribution is mandatory: an
authorship-bearing field, once present, must carry a non-empty value.

**Authorship-bearing fields** (the registry at
`reconciliation/authorship-fields.yaml` is the canonical list):

- `**Owner**` in CR doc headers (`change-requests/CR-*.md`)
- `**Author**` in CR doc headers
- `audit.author` in entity record YAML
- `authors[].name`, `authors[].given-names`, `authors[].family-names` in
  `CITATION.cff`

## R2. Maintainer-review cardinal rule

Emmanuel A. Otchere is the maintainer and reviewer of all contributions
in every `technehub-labs/*` repository. No contribution is published
(merged, tagged, or released) without his recorded review. Every
contribution surface that carries authorship must also carry a
review-bearing field naming the maintainer: `**Reviewer**` in CR
documents, `audit.reviewed_by` in entity records.

## How the rules are enforced

`scripts/check_authorship.py` (gate [32] in the rollup, blocking)
enforces R1 and R2 mechanically. The gate is data-driven from
`reconciliation/authorship-fields.yaml`; adding a new authorship- or
review-bearing field to the registry is itself a CR-level change, not a
gate-level relaxation. Three sub-rules:

- **AUT-001 (blocking)**: every authorship-bearing field that is present
  must carry a non-empty value. Any contributor identity is allowed,
  including AI agents and tools.
- **AUT-002 (blocking)**: every authored contribution surface must
  record review by the maintainer (`Emmanuel A. Otchere`); a missing,
  empty, or non-maintainer review field is a finding.
- **AUT-003 (advisory, blocking under `--strict`)**: a published value
  must not be an unresolved template placeholder unless the field opts
  in with `allow_placeholders`.

## How to extend

Adding a new authorship-bearing field (a new `package.json author`
field, a new schema, a new contribution template) is a CR-level change:

1. Edit `reconciliation/authorship-fields.yaml` to add the new field's
   path, file glob, and kind.
2. Add a test to `tests/test_check_authorship.py` for the new field.
3. Land the change via PR; CI will block any merged authorship field
   that violates the rule.

