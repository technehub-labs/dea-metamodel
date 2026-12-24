# Measurement Catalogue Architecture

## Purpose

`dea-catalog-measurements` is the proposed governed home for runtime performance records. It complements, but does not extend or duplicate, `dea-catalog-metrics`.

| Concern | Authority |
|---|---|
| Metric meaning and calculation specification | `dea-catalog-metrics` |
| Measurement and MeasurementObservation semantics | `dea-metamodel` |
| Baseline and PerformanceTarget semantics | `dea-metamodel` |
| Root-model allocation and lifecycle | `dea-architecture-framework` |
| Catalogue portfolio registration | `dea-governance` |
| Runtime Measurement, MeasurementObservation, Baseline and PerformanceTarget records | `dea-catalog-measurements` |
| Runtime execution, retry, calculation and telemetry transport | Runtime / source systems |

## Record boundary

The catalogue contains four record types:

- **Measurement:** a version-pinned application of one Metric to one subject, with method, execution mode, temporal context, lifecycle and provenance.
- **MeasurementObservation:** a separately addressable value/result produced by one Measurement. It is not collapsed into the Measurement payload.
- **Baseline:** a governed reference point for a Metric and subject.
- **PerformanceTarget:** a governed desired value or range for a Metric and subject.

Assessment records are excluded. Threshold and PerformanceInterpretation ownership remains a separate allocation decision. MeasurementConfiguration is not introduced as an entity; the existing embedded `configuration` and optional `configuration_reference` remain.

## Identity contract

The catalogue uses deterministic SHA-256 identifiers derived from canonical immutable identity keys, not from full mutable record content. This is a catalogue-specific identity allocation policy proposed under EGV-002/003 and EGV-004; it is not represented as an already-adopted org-wide hash standard.

Canonical input is UTF-8 JSON with sorted object keys, no insignificant whitespace, NFC-normalized strings, and normalized scope arrays. The digest is 64 lowercase hexadecimal characters.

### Measurement

A Measurement is an execution attempt, not the logical event grouping key. CR-MET-004 permits retries and corrected executions to share `logical_measurement_event`; they still need distinct historical record identities.

The catalogue profile requires a producer-issued UUIDv7 `measurement_occurrence_id`:

- same execution attempt across transport retries: reuse the occurrence ID;
- new attempt after failed/rejected execution: new occurrence ID;
- correction after a completed execution: new occurrence ID, same logical event key, prior record superseded.

The identifier hashes the exact Metric reference/version, subject, reporting-period bounds, logical event key (when present) and occurrence ID:

```
dea:measurement-<sha256(canonical(identity tuple))>
```

### MeasurementObservation

The catalogue profile requires a UUIDv7 `observation_occurrence_id`. Its identity hashes `produced_by` plus the occurrence ID:

```
dea:measurement-observation-<sha256(canonical(identity tuple))>
```

Uniqueness is enforced for `(produced_by, observation_occurrence_id)`. Correction and supersession continue to use the existing CR-MET-011 contracts.

### Baseline

The identity key is:

```json
{
  "reference_metric_ref": "<exact metric id@version>",
  "subject_ref": "<canonical subject id>",
  "kind": "<baseline kind>",
  "applicable_period": "<period reference>",
  "organizational_scope": "<normalized scope>"
}
```

The ID is `dea:baseline-<sha256(canonical(identity key))>`. Reference value, methodology, evidence, approval and description are versioned content, not identity.

### PerformanceTarget

The identity key is:

```json
{
  "target_metric_ref": "<exact metric id@version>",
  "target_subject_ref": "<canonical subject id>",
  "target_scope": "<normalized scope>",
  "effective_period": "<period reference>",
  "associated_objective_ref": "<canonical objective id or null>"
}
```

The ID is `dea:performance-target-<sha256(canonical(identity key))>`. Target value/range, direction, owner, rationale and approval are versioned content, not identity.

## Storage and snapshot policy

```text
measurements/YYYY/MM/<measurement-id>.yaml
observations/YYYY/MM/<observation-id>.yaml
governance/baselines/<baseline-id>.yaml
governance/performance-targets/<target-id>.yaml
indexes/measurements/YYYY/MM.yaml
indexes/observations/YYYY/MM.yaml
indexes/governance.yaml
CATALOG.yaml
```

Measurement partitions use UTC `measurement_time`; Observation partitions use UTC `observed_at`. These paths are storage partitions only and do not replace reporting-period, valid-time, transaction-time or publication-time semantics.

The root catalogue index and monthly manifests are generated, never hand-edited. Published snapshots are pinned by immutable Git commit SHA. Historical records remain addressable; corrections append and supersede rather than delete. Archive is not an entity lifecycle status. Raw high-frequency telemetry remains in source systems. Aggregated results are separate Measurement records with `execution_mode: aggregated` and traceable source evidence.

## Admission gates

The new catalogue must validate canonical metamodel schemas, occurrence IDs and deterministic IDs, exact Metric version pins, subject resolution against pinned owner-catalogue snapshots, Measurement lifecycle and logical-event uniqueness, Observation parent/correction integrity, Baseline/Target identity-key uniqueness, required provenance/evidence, and generated index freshness.

Resolution occurs during conformance/build processing against immutable snapshots. Deployed runtimes do not resolve live catalogue references.

## Allocation sequence

The root model already places MMT, MOBS, BSL and PTG in the orthogonal `measurement-dimension`, with L1–L5 scope. The new catalogue allocation must preserve that placement.

1. Create and scaffold the repository and its generic projection receiver.
2. Register it in the dea-governance catalogue portfolio.
3. Assign the four root-model `catalog_repo` pointers in CR-AR-FMWK-21, preserving `status: planned` and dimension/scope.
4. Generate `metamodel-pointer.yaml` from the published root-model release; do not hand-edit it.
5. Bind the four metamodel `catalog_repo` pointers and regenerate registry/projections.
6. Align and qualify independent OpenDEAM and OpenDEA metamodel pins.
