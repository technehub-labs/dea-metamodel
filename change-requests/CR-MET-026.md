# CR-MET-026: Task as a Canonical Performance Target

| Field | Value |
|---|---|
| CR id | CR-MET-026 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Implemented (PR #238; merge commit `184912d2a083cadc4f0e6acd18b10097cf5435f5`) |
| Date | 2026-12-25 |
| Scope | Normative `dea:performs` endpoint semantics, relationship registry, conformance and documentation |
| Related | dea-metamodel issue #237; dea-catalog-business-processes issue #268; dea-catalog-value-streams issue #27; CR-MET-025 / PR #227 |

## 1. Objective

Close the canonical metamodel gap that prevents an Actor or Role from being related directly to a Task as its performer. The Task entity and generic relationship-instance representation already exist; the missing contract element is Task's eligibility as a target of `dea:performs`.

## 2. Ratified decision

Following the semantic proposal in issue #237 and the user's approval, extend the existing `dea:performs` relationship to include `dea:Task` as an additional target.

Do not introduce a separate Task-performance predicate. Task is a unit of work and the assertion that an entity carries it out is the same execution semantics already represented by `dea:performs`.

| Contract element | Normative decision |
|---|---|
| Canonical relationship | `dea:performs` |
| Direction | Performer → performed entity |
| Sources | Existing Actor, Orchestrator, OrganizationalUnit and Role |
| Targets | Existing Behavior, Orchestration, BusinessFunction and BusinessProcess; add Task |
| Inverse | `dea:performed-by` |
| Cardinality | Retain source and target `0..*` |
| Temporal | Retain `true` |
| Provenance | Retain `optional`; no provenance-policy expansion is included in this approval |
| Status / lifecycle | Retain normative / active |

## 3. Semantic boundaries

1. **Performance means execution.** The relationship asserts that the source carries out the Task. It does not represent assignment, accountability, approval, consultation, ownership, resource provision, or a generic responsibility label.
2. **Actor and Role remain distinct.** Actor → Role assignment continues to use `dea:fulfills`. A Role identifier is never an Actor identifier. An Actor performing in a Role capacity requires the independently valid, temporally applicable `dea:fulfills` assertion; this CR does not infer that assertion.
3. **No upward propagation.** A Task performer assertion does not automatically establish performance of a parent Activity, Business Process, or ValueStream stage. Each higher-level assertion requires its own evidence and explicit relationship instance.
4. **No lifecycle promotion.** Adding Task to the target vocabulary does not promote any Task, Actor, Role, or relationship instance from candidate/proposed to active.
5. **No scalar-reference duplication.** Task continues to use the canonical relationship-instance representation. No bespoke `actor_ref` or `role_ref` field is introduced.

## 4. Compatibility and scope

This is an additive target-vocabulary extension. Existing source types, target types, inverse, cardinality, temporal semantics and provenance setting are unchanged. The relationship-instance schema already includes the `performs` relationship type and the Task entity schema already exposes canonical relationship instances; neither needs a structural change for this endpoint extension.

The extension does not retrospectively qualify existing free-text Task responsibility labels, worked examples, owner/stakeholder assertions, or candidate records as performance evidence.

## 5. Downstream adoption

- Business Processes catalogue adoption remains separately governed by issue #268: expose the canonical relationship instance in its Task contract and implement catalogue-side referential-integrity and conformance checks.
- Value Streams issue #27 remains gated. The 40 stage-level `actor_refs` remain empty until independently evidenced Task performers and any higher-level stage assertions are qualified.
- CR-MET-025 Actor → Role fulfilment semantics are unchanged.

## 6. Acceptance criteria

1. Normative `dea:performs` target types include `dea:Task`.
2. The authoritative relationship registry agrees with the normative source.
3. Existing endpoint types, direction, inverse, cardinality, temporal setting and optional provenance remain unchanged.
4. Conformance accepts valid Actor → Task and Role → Task relationship instances and rejects invalid endpoint types.
5. Documentation explicitly distinguishes performance from assignment/responsibility and prohibits automatic upward propagation.
6. The repository's generated projections and complete conformance/workflow suite are reconciled and pass.

## 7. Non-goals

No new relationship, entity, scalar reference field, provenance-policy change, lifecycle promotion, catalogue-record mutation, Actor admission, ValueStream stage assignment, or metamodel release-version increment is included.
