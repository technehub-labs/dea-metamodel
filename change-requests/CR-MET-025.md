# CR-MET-025: Actor–Role Fulfilment and Measurement Subjects

| Field | Value |
|---|---|
| CR id | CR-MET-025 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Implemented (PR #227) |
| Date | 2026-12-14; implemented 2026-12-14 |
| Scope | Normative relationship semantics, relationship registry, relationship-instance schema, migration crosswalk, SQLite / TypeScript / RDF / viewer projections, conformance |
| Related | dea-metamodel issue #222; dea-catalog-roles issue #45; OpenDEAM root model v0.9.3 |

## 1. Objective

Close two connected semantic gaps in the canonical metamodel:

1. The normative Role definition says an Actor fulfils a Role, and the upstream OpenDEAM relationship matrix contains the corresponding Role → Actor inverse edge, but the metamodel has no canonical Actor–Role relationship.
2. The `dea:measures-subject` target vocabulary excludes Actor and Role even though both are legitimate entities that may be measured.

The two changes are governed together because the canonical Actor–Role assignment is also the semantic basis for treating Actor and Role as independently measurable subjects.

## 2. Decision: canonical Actor–Role fulfilment

**Decision:** establish `dea:fulfills` as the canonical relationship, directed from Actor to Role.

| Property | Normative decision |
|---|---|
| Canonical ID | `dea:fulfills` |
| Label | Fulfils Role |
| Category | realization |
| Direction | Actor → Role |
| Generated inverse view | `dea:fulfilled-by` (Role → Actor) |
| Source endpoint | `dea:Actor` only |
| Target endpoint | `dea:Role` only |
| Cardinality | source `0..*`; target `1` |
| Temporal | true |
| Provenance | required |
| Lifecycle | active |

The cardinality is the direction-reversed form of the upstream OpenDEAM v0.9.3 matrix declaration, Role → Actor, `fulfilled by`, `1:0..N`. It preserves the upstream multiplicity: each Actor is associated with exactly one Role through this relationship, and a Role may be fulfilled by zero or more Actors. The generated inverse view carries the original Role → Actor orientation.

The Role's Organizational Unit is the assignment context expressed by the Role definition. This relationship does not replace or imply an Actor-to-OrganizationalUnit membership relationship.

### 2.1 Semantic boundaries

- `dea:fulfills` records the Actor's role assignment.
- `dea:performs` records execution of a Behavior, Orchestration, Business Function, or Business Process. A role assignment does not assert that a particular activity was performed.
- `dea:requires` continues to express the Role → Skill dependency. It is not an Actor–Role relationship.
- The relationship is temporal and provenance-required so that assignment changes and the basis for each assertion remain auditable.

The legacy upstream edge label `fulfilled by` is accepted in the relationship crosswalk as the inverse view of `dea:fulfills`, not as a second stored relationship.

## 3. Decision: measurement-subject eligibility

Extend the target endpoint set of `dea:measures-subject` with:

- `dea:Actor`
- `dea:Role`

The relationship remains Measurement → measured entity, with its existing 1:1 cardinality, inverse `dea:measured-by`, temporal setting, and required provenance. The eligible subject set therefore grows from 16 to 18 entity types. No existing target is removed or reinterpreted.

## 4. Derived artefacts

The implementation aligns:

- `metamodel/registry/relationships.yaml` and `metamodel/registry/entities.yaml` with the 1.1.0 manifest;
- `schemas/relationships/relationship-instance.json` with the new canonical `fulfills` type;
- `metamodel/migration/relationship-crosswalk.yaml` with the accepted inverse mapping;
- SQLite relationship-type constraint, TypeScript relationship vocabulary, RDF ObjectProperty, and viewer edge projection;
- conformance tests for endpoint direction, cardinality, inverse, provenance, registry/schema agreement, measurement eligibility, and preservation of Role → Skill `requires`.

## 5. Versioning

The existing 1.0.0 release baseline is retained for this implementation tranche, consistent with the repository's additive CR landing practice. No existing relationship instance or measurement-subject target is invalidated. A canonical release-version increment is deferred to the next governed release cut.

## 6. Acceptance criteria

1. `dea:fulfills` is normative, Actor → Role, inverse-aware, temporal, provenance-required, and constrained to the exact Actor/Role endpoint types.
2. Its cardinality preserves the upstream Role → Actor `1:0..N` declaration.
3. The upstream `fulfilled by` crosswalk entry is accepted and resolves to `dea:fulfills` as an inverse view.
4. Registry, relationship-instance schema, SQLite, TypeScript, RDF, and viewer projections agree.
5. `dea:measures-subject` permits Actor and Role, without changing its existing 1:1 contract or removing any target.
6. Role → Skill `dea:requires` semantics remain intact.
7. Conformance and repository CI pass.

## 7. Non-goals

- Does not add or redefine Actor, Role, Skill, or OrganizationalUnit.
- Does not change the Role definition's meaning or the existing `dea:performs` / `dea:requires` relationships.
- Does not change the upstream root model's entity allocations or introduce a second inverse relationship.
- Does not change existing measurement records or require a migration of existing relationship instances.
