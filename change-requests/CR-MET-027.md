# CR-MET-027 — Governed Measurement Catalogue and Runtime Record Identity

| Field | Value |
|---|---|
| CR id | CR-MET-027 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-24 |
| Scope | Measurement catalogue boundary, runtime-record identity, reference integrity, snapshot and retention architecture |
| Target repositories | `dea-metamodel`, `dea-architecture-framework`, `dea-governance`, and the proposed `dea-catalog-measurements` |
| Related | dea-metamodel#225; dea-metamodel#224; CR-MET-003/004/006/007/010/011/025; CR-AR-FMWK-05/18/19/20; dea-governance CR-012/013 |

## 1. Objective

Establish the governed catalogue boundary and identity contract for runtime performance records. The existing OpenDEAM model defines Metric specifications, Measurement execution, MeasurementObservation results, Baselines and PerformanceTargets, but the runtime records have no allocated catalogue home.

The proposed catalogue is separate from `dea-catalog-metrics`. The latter remains the owner of reusable Metric specifications; it must not become the high-write ledger for individual executions and per-subject governance objects.

This CR records the architectural decision and the metamodel-side identity contract. The catalogue repository bootstrap, root-model allocation and `catalog_repo` pointer binding are dependent implementation steps and MUST NOT be represented as complete until their own evidence is merged and qualified.

## 2. Architectural decisions

### D1 — Dedicated runtime measurement catalogue

Create `technehub-labs/dea-catalog-measurements` as the governed home for runtime measurement records. The repository is a versioned semantic ledger, not a telemetry transport, time-series database, workflow engine or raw-data lake.

### D2 — Bind the result entity as well as the execution and governance entities

The catalogue owns four existing metamodel entities:

| Entity | Alias | Responsibility |
|---|---|---|
| `dea:Measurement` | MMT | Execution record: Metric version, measured subject, method, context, lifecycle, execution mode and evidence |
| `dea:MeasurementObservation` | MOBS | Addressable observed result produced by a Measurement, including value, unit, temporal context, verification and provenance |
| `dea:Baseline` | BSL | Governed reference point for comparison |
| `dea:PerformanceTarget` | PTG | Governed desired value or range for a subject and Metric |

**MeasurementObservation is included deliberately.** It is a first-class entity produced by Measurement under CR-MET-003, not an inline value on the Measurement. Binding only Measurement, Baseline and PerformanceTarget would leave the actual observed values without a governed home.

### D3 — Preserve adjacent boundaries

- `dea-catalog-metrics` remains unchanged as the owner of reusable Metric specifications.
- `dea:Assessment` and the assessment sub-metamodel remain outside this catalogue.
- `dea:Threshold` and `dea:PerformanceInterpretation` are not bound by this CR; their ownership is a separate decision and must not be inferred from this allocation.
- No `dea:MeasurementConfiguration` entity is introduced. Existing `configuration` and `configuration_reference` properties remain the representation; a referenced external configuration must be versioned and resolvable under its own authority.

### D4 — Stable identity-key hashes, not hashes of mutable record content

The original issue proposal referred to an org-wide content-hash form. CR-012 EGV-002/003/004 establishes persistent identity, explicit uniqueness/collision policy and identity continuity; it does not itself mandate hashing the complete record content.

This CR therefore proposes a catalogue-specific **identity-key hash**. The digest is computed from a canonical, immutable identity tuple, never from the full mutable record payload. Mutable values, descriptions, ownership, approval and evidence revisions MUST NOT change the identifier while the underlying entity remains the same. This preserves EGV-004.

Canonical encoding: UTF-8 JSON with object keys sorted lexicographically, no insignificant whitespace, strings normalized to Unicode NFC, and scope arrays normalized as sorted unique values. SHA-256 is rendered as 64 lowercase hexadecimal characters.

### D5 — Measurement execution identity

CR-MET-004 distinguishes a logical measurement event from an execution attempt. A retry or correction may reuse `logical_measurement_event` while requiring a separate historical Measurement record. Therefore the logical event key alone MUST NOT be the Measurement identifier.

Add optional metamodel property `measurement_occurrence_id` to `dea:Measurement`. The base metamodel schema keeps it optional for backward compatibility; the measurement catalogue admission profile MUST require it.

- It is a producer-issued UUIDv7 identifying one execution attempt.
- A transport retry of the same attempt MUST reuse the same occurrence ID.
- A new attempt after a failed/rejected execution, or a correction after a completed execution, MUST use a new occurrence ID.
- If present, `logical_measurement_event` remains the stable idempotency/group key shared by attempts for the same logical event.

The catalogue identifier is:

```
dea:measurement-<sha256(canonical({
  applies_metric,             # exact Metric identifier and version
  measures_subject,           # canonical subject identifier
  reporting_period_start,
  reporting_period_end,
  logical_measurement_event,  # null only where the existing CR-MET-004 rule permits
  measurement_occurrence_id
}))>
```

The catalogue admission gate MUST enforce that no two Measurement records with the same non-null `logical_measurement_event` are both in `completed` state. Failed/rejected attempts and corrected/superseded records remain historically addressable.

### D6 — MeasurementObservation identity

Add optional metamodel property `observation_occurrence_id` to `dea:MeasurementObservation`; the catalogue admission profile MUST require it as a producer-issued UUIDv7. A transport retry of the same output MUST reuse it; a distinct output or correction MUST use a new value.

```
dea:measurement-observation-<sha256(canonical({
  produced_by,
  observation_occurrence_id
}))>
```

The uniqueness constraint is `(produced_by, observation_occurrence_id)`. Corrections and supersession continue to use CR-MET-011's `corrects_observation_ref`, `dea:supersedes`, record-state and provenance semantics. Historical observations are not deleted.

### D7 — Baseline and PerformanceTarget identity

Baseline and PerformanceTarget are governed objects, not execution events. Their IDs are hashes of stable identity tuples; their mutable content is versioned under the same ID.

| Record | Immutable identity tuple | Examples of mutable/versioned content |
|---|---|---|
| Baseline | Exact versioned Metric reference; subject reference; `kind`; `applicable_period`; normalized `organizational_scope` | Reference value, methodology, source evidence, approval status, description |
| PerformanceTarget | Exact versioned Metric reference; subject reference; normalized `target_scope`; `effective_period`; `associated_objective_ref` (null when absent) | Target value/range, direction, owner, rationale, approval status |

Identifiers:

- `dea:baseline-<sha256(canonical(identity tuple))>`
- `dea:performance-target-<sha256(canonical(identity tuple))>`

A change to a key field denotes a different baseline/target identity and requires an explicit new record with the applicable supersession or lifecycle relation. A change to mutable content increments the record version and preserves identity. The catalogue MUST reject duplicate identity tuples and verify that the ID digest matches the canonical tuple.

Metric references in published Baseline, PerformanceTarget and Measurement records MUST pin the exact Metric semantic version. The referenced Metric and subject MUST resolve against owner-controlled catalogue indexes at immutable validation snapshots; a floating branch or unpinned live lookup is not acceptable.

## 3. Catalogue layout, partitioning and retention

The repository separates high-write event records from lower-write governance objects:

```text
dea-catalog-measurements/
├── measurements/YYYY/MM/<measurement-id>.yaml
├── observations/YYYY/MM/<observation-id>.yaml
├── governance/
│   ├── baselines/<baseline-id>.yaml
│   └── performance-targets/<target-id>.yaml
├── indexes/
│   ├── measurements/YYYY/MM.yaml
│   ├── observations/YYYY/MM.yaml
│   └── governance.yaml
├── schemas/                  # catalogue admission/profile contracts
├── scripts/                  # deterministic identity, index and conformance tools
├── tests/
├── change-requests/
├── metamodel-pointer.yaml    # generated from the approved OpenDEAM release
└── CATALOG.yaml              # generated root index
```

- Measurement partitions use UTC `measurement_time`; Observation partitions use UTC `observed_at`. Reporting-period fields retain their independent semantic meaning and MUST NOT be inferred from storage paths.
- Monthly index shards are generated. `CATALOG.yaml` is the generated root index over the partition manifests and governance records.
- A published snapshot is pinned by immutable Git commit SHA. Closed historical partitions remain addressable; archival is a storage/retention state, not an entity `lifecycle_status`.
- Governed records are not deleted to manage volume. Corrections append new records and preserve the supersession/correction chain. Raw high-frequency telemetry remains in its source system and is not copied wholesale into this repository.
- Aggregated/rolled-up results are separate Measurement records with `execution_mode: aggregated` and evidence/provenance references to their contributing records. A roll-up never replaces its source Measurements or Observations.

## 4. Reference integrity and admission gates

The catalogue is the governed ledger; it does not own the referenced Metric or subject definitions.

The conformance pipeline MUST validate:

1. The record conforms to the canonical metamodel schema and the catalogue admission profile.
2. `applies_metric`, `reference_metric_ref` and `target_metric_ref` resolve to an exact version of a Metric record in the pinned Metrics catalogue snapshot.
3. `measures_subject`, `subject_ref` and `target_subject_ref` resolve to the correct entity type in the pinned owning catalogue snapshot. Actor and Role are eligible direct subjects under CR-MET-025.
4. Measurement and Observation identity digests match their canonical immutable identity tuples; occurrence IDs are valid UUIDv7 values and unique within the catalogue.
5. Baseline and Target identity digests match their canonical keys; duplicate identity tuples are rejected.
6. No two Measurements with the same non-null `logical_measurement_event` are both completed.
7. Every Observation resolves its `produced_by` Measurement; correction/supersession links resolve and preserve the prior record.
8. Published or relied-upon Observations carry the required `provenance_reference` and supporting evidence under CR-MET-011.
9. Lifecycle transitions, execution modes, verification states, approval status and record versions conform to the existing vocabularies and schemas.
10. Generated monthly indexes and `CATALOG.yaml` are current and deterministic.

Reference resolution is a build/conformance-time operation against pinned snapshots. The repository MUST NOT introduce live catalogue resolution into deployed runtimes.

## 5. Pipeline and operational boundary

Automated emitters (observability systems, CI runners, agents and enterprise integrations) submit governed records through the catalogue's controlled admission path. The repository is not a message queue, calculation engine, scheduler, retry engine or time-series database.

The metamodel owns semantics, schemas, legal states, identity fields and conformance requirements. Runtime services own execution, retry scheduling, calculations, source-system integration and transport. The catalogue owns admitted record identity, versioned history, references and the published snapshot.

Consumers may read a pinned catalogue snapshot for reporting and analysis. They MUST NOT depend on a mutable default branch or require a live lookup of upstream catalogues to interpret an already-published record.

## 6. Allocation and cross-repository sequence

The OpenDEAM v0.9.3 root model already declares MMT, MOBS, BSL and PTG in the orthogonal `measurement-dimension`, with scope L1–L5, status `planned` and `catalog_repo: null`. The allocation is therefore not a new layer or a new dimension.

The binding sequence is:

1. Create and scaffold `technehub-labs/dea-catalog-measurements` with the generic projection receiver, catalogue generator and admission gates.
2. Register the new catalogue in `dea-governance/registers/catalog-portfolio.yaml` under CR-013's maintenance rule.
3. Land root-model CR-AR-FMWK-21: set `catalog_repo: dea-catalog-measurements` for MMT, MOBS, BSL and PTG; preserve `status: planned`, `dimension: measurement-dimension` and L1–L5 scope; patch-release the root model as governed.
4. Replay the published root-model release through the canonical fan-out. The receiving repository MUST generate its `metamodel-pointer.yaml`; no manual pointer editing.
5. Land the metamodel-side `catalog_repo` binding for `dea:Measurement`, `dea:MeasurementObservation`, `dea:Baseline` and `dea:PerformanceTarget`; regenerate the registry and dependent projections. This pointer-only allocation does not redefine their semantics.
6. Align the new catalogue's allocation validator to the reusable implementation SHA and exact OpenDEAM release as separate pins; retain the independent OpenDEA metamodel pin.
7. Run post-merge catalogue, identity, referential-integrity, snapshot and allocation qualification. Promote lifecycle from `planned` only when the catalogue's actual content satisfies the governed promotion criteria.

The root model remains the allocation authority; the metamodel remains the semantic authority; dea-governance remains the portfolio-registration authority; the catalogue owns its records and generated index.

## 7. Explicit non-goals

- No new metamodel entity or relationship is introduced by this CR.
- No Assessment or assessment-subtree records are admitted here.
- No Threshold or PerformanceInterpretation catalogue allocation is inferred.
- No MeasurementConfiguration entity is introduced.
- No raw telemetry retention or real-time query service is implemented.
- No universal Baseline or PerformanceTarget values are prescribed.
- No Metric specification is copied into the runtime catalogue.

## 8. Acceptance criteria

- [ ] Identity properties for Measurement and MeasurementObservation are declared in the metamodel schemas and covered by conformance tests.
- [ ] Stable identity-key hashing and UUIDv7 occurrence semantics are implemented and tested in the new catalogue.
- [ ] Baseline and PerformanceTarget identity keys preserve EGV-004 across content revisions.
- [ ] MeasurementObservation is included in the runtime catalogue boundary with Measurement, Baseline and PerformanceTarget.
- [ ] New catalogue is created, scaffolded and registered under CR-013.
- [ ] Root-model CR-AR-FMWK-21 assigns all four entities to the new catalogue without changing their dimension or scope.
- [ ] Metamodel `catalog_repo` pointers are bound and generated registry/projections agree.
- [ ] Generic projection receiver, exact release pins, identity checks, reference gates and deterministic indexes pass.
- [ ] Post-merge validation and allocation workflows pass on the merge commit.
- [ ] No Metric, Assessment or raw telemetry ownership is duplicated.

## 9. Implementation status

This proposal is independent of the Actor/Role eligibility change (CR-MET-025) and composes with it. The repository `dea-catalog-measurements` does not yet exist in the accessible TechNeHub Labs repository portfolio. Accordingly, this CR does not prematurely set any `catalog_repo` pointer. The repository bootstrap and root allocation are prerequisites to the binding implementation, not evidence to be assumed.
