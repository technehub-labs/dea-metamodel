# CR-MET-034: Blueprint Semantic-Version Schema Pattern Correction

| Field | Value |
|---|---|
| CR id | CR-MET-034 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Implemented (PR #255 merged at `f712b0dfe5a94a73a5881cc25c12f3c4d0bfb6f1`) |
| Date | 2026-12-30 |
| Scope | Correct the Blueprint Draft-07 JSON Schema version pattern and add regression conformance coverage |
| Related | dea-metamodel issue #221; Blueprint catalogue schema-consumer qualification |
| Change class | Defect correction to a published schema contract; no entity semantics or metamodel version change |

## 1. Objective and evidence

Correct the Blueprint `version` property pattern so it accepts the same three-component numeric version syntax used by the other entity schemas.

The reported defect is confirmed in `schemas/entities/blueprint.json`: the JSON string contains an additional escaping layer, so the regular expression evaluated after JSON parsing matches literal backslashes rather than numeric components and escaped dots.

The same property in `schemas/entities/actor.json`, `schemas/entities/skill.json` and `schemas/entities/business-capability.json` uses the correct pattern. This establishes the repository's current schema convention as a three-component numeric version, not full SemVer 2.0.0 with prerelease/build metadata.

## 2. Source-of-truth finding

The repository contains no Blueprint-specific JSON Schema generator or schema template. The existing `generate_pydantic.py` consumes `schemas/entities/blueprint.json` to generate the Pydantic model; it does not generate the JSON Schema. The JSON Schema is therefore the validation contract being corrected, not an output to be regenerated from a nonexistent schema generator.

This CR does not invent a new generation pipeline or modify the normative entity definition, which does not specify a distinct Blueprint version grammar.

## 3. Decision

Set the Blueprint `version` pattern to the exact established three-component numeric pattern used by peer entity schemas:

```regex
^\d+\.\d+\.\d+$
```

The schema remains Draft 7. The accepted examples are `1.2.3`, `0.1.0` and `10.20.30`. The rejected examples include `1.2`, `1.2.3.4`, `v1.2.3`, `1.x.3` and the empty string.

This contract is intentionally not expanded to full SemVer 2.0.0 prerelease/build syntax: peer schemas and the shared conformance fixture establish the narrower existing contract.

## 4. Implementation

- Correct only the Blueprint `version.pattern` in `schemas/entities/blueprint.json`.
- Add a conformance test that parses the actual schema, checks the exact canonical pattern, and validates the positive and negative examples against Draft-07.
- Do not hand-edit `pydantic/blueprint.py`; regenerate it only if the schema change produces a model difference. The current Pydantic version field is a string and does not encode this regex constraint.
- Keep `metamodel_version`, entity identity, lifecycle, SQLite and TypeScript contracts unchanged.

## 5. Acceptance criteria

1. The parsed JSON Schema pattern is exactly `^\\d+\\.\\d+\\.\\d+$`.
2. Positive version examples validate and all listed negative examples are rejected.
3. The schema parses as JSON and validates as Draft-07.
4. The correction matches the existing peer entity-schema convention.
5. The conformance regression test passes.
6. No unrelated generated artifact, entity semantics or metamodel version is changed.

## 6. Non-goals

- Does not redefine the repository-wide versioning policy or adopt the complete SemVer 2.0.0 grammar.
- Does not create a JSON Schema generator.
- Does not change the Blueprint Pydantic interface, SQLite table, TypeScript interface, Blueprint catalogue records or catalogue pin.
