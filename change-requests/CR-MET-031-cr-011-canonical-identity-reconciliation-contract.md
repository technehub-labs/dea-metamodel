# CR-MET-031: Canonical External Identity and Reconciliation Contracts

| Field | Value |
|---|---|
| CR id | CR-MET-031 |
| **Owner** | Emmanuel A. Otchere |
| **Author** | OpenDEA architecture programme |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Accepted |
| Date | 2026-12-26 |
| Scope | Canonical identity interoperability contracts and runtime alignment required to qualify CR-MET-029 AC-07 |
| Depends on | CR-011; CR-MET-029; CR-MET-030; CR-MET-006 temporal semantics; CR-MET-011 provenance semantics; CR-7 governance policy model |
| Change class | Proposed additive profile/entity/relationship/schema/runtime contract; no implementation authorized until accepted |

## 1. Objective and decision boundary

CR-MET-029 depends on CR-011 for source-scoped external identifiers and entity reconciliation. CR-MET-030 established that executable Phase 1/2 runtime structures already exist, but they are not aligned to a complete canonical metamodel contract and have material documentation, temporal, uniqueness, merge and policy-scope gaps.

This CR defines the proposed canonical contract and runtime alignment. It is intentionally additive and must not create a second interoperability engine. Existing runtime structures are to be reconciled and evolved against the accepted contract.

This CR does not authorize catalogue migration, Party record conversion, changes to existing external_references fields, or automatic canonical entity merging.

## 2. Binding invariants

The implementation MUST preserve:

1. OpenDEA canonical entity IDs remain OpenDEA-issued. External identifier values are never adopted as canonical IDs.
2. External identifiers are source-scoped by source system and identifier scheme/type; identifier text alone is not globally unique.
3. An ExternalIdentifier points to one canonical dea:Entity for one valid-time assertion. A canonical entity may have multiple external identifiers.
4. A source identifier cannot identify two canonical entities concurrently. Reuse by a source is permitted only across non-overlapping validity intervals with explicit evidence and history.
5. Identity resolution is an auditable determination, not a silent merge. Candidate generation, match confirmation and canonical entity consolidation are distinct operations.
6. Party and non-Party entities are equally eligible canonical targets. No Party-specific identifier mechanism is introduced.
7. Conflicting source assertions are retained. Authority selection does not erase losing values or their evidence.
8. Authority is specific to a source and property/assertion class. An undeclared source has no authority by default.
9. Valid time, observation/evidence time, transaction/record time and decision time remain distinct.
10. Existing Actor, Stakeholder and EcosystemActor external_references remain backward compatible until a separately approved migration.
11. EvidenceSource is not redefined as ExternalSystem; Provenance is not generalized by changing its current MeasurementObservation-specific meaning.
12. No source, identifier, match or merge is inferred from names, email addresses, domains, registration strings or archetypes alone.

## 3. Profile placement

### 3.1 Interoperability Profile

Introduce a dedicated profile:

- Identifier: dea:interoperability
- Name: OpenDEA Interoperability Profile
- Dependencies: dea:core, dea:governance and dea:assessment.
- Purpose: governed external-system identity, source-scoped identifiers, entity reconciliation and source-conflict representation.
- It MUST NOT redefine Core, Governance or Assessment semantics.

The profile dependency graph must remain acyclic. Existing Evidence, EvidenceSource and EvidenceArtifact are reused through the Assessment dependency; Policy, PolicyRule and Authority are reused through Governance.

### 3.2 Governance extension

Add dea:AuthorityPolicy as a specialization of dea:Policy in the Governance Profile. It retains the common Policy identity and lifecycle while adding structured source/property authority assignments, effective interval and tie-breaker semantics. Do not maintain a parallel generic Policy record for the same authority policy.

## 4. Canonical entity contracts

### 4.1 ExternalSystem

Introduce dea:ExternalSystem as an Interoperability Profile entity.

It represents an independently identifiable external information system or authoritative source participating in exchange or reconciliation. It is not synonymous with EvidenceSource.

Required semantic attributes:
- system_type;
- provider;
- product_or_service_version, where relevant;
- endpoint_reference (a locator, not a credential);
- authentication_reference (secret-store reference only; never a credential);
- classification;
- accountable_owner;
- declared_capabilities;
- lifecycle status.

Credentials, tokens, passwords, private keys and secrets MUST NOT be stored in the metamodel record.

### 4.2 ExternalIdentifier

Introduce dea:ExternalIdentifier as a first-class, independently addressable identity-link record.

Required semantic attributes:
- identifier_value;
- identifier_type or scheme;
- source_record_state, where the source exposes one;
- valid-time interval;
- observed_at and recorded_at;
- provenance/evidence references.

Required relationships:
- issued-by: ExternalIdentifier → ExternalSystem; exactly one source system.
- identifies: ExternalIdentifier → dea:Entity; exactly one canonical target for the asserted valid-time interval.

Cardinality and integrity:
- One ExternalIdentifier record has exactly one source system and one canonical target.
- One canonical Entity may have zero or many ExternalIdentifier records.
- Uniqueness is scoped by (ExternalSystem, identifier_type, identifier_value) over valid time.
- The same scoped identifier MUST NOT have overlapping active target intervals.
- Reuse after retirement or deletion requires an explicit non-overlapping interval and source evidence.
- A change of canonical target closes/supersedes the old assertion and creates a new, auditable assertion; it does not overwrite history.
- Confidence belongs to the reconciliation determination, not as an unexplained intrinsic property of the identifier link.

### 4.3 EntityResolution

Introduce dea:EntityResolution as a first-class resolution case and decision record.

Required semantic attributes:
- source_system_ref;
- source_identifier_value and identifier_type;
- resolution_state;
- match_method;
- match_score, where calculated;
- review_required;
- evidence references;
- decision_actor_ref;
- decision_at and recorded_at;
- rationale and resolution history.

Resolution states preserve CR-011's vocabulary: UNMATCHED, CANDIDATE, MATCHED, MERGED, CONFLICTING and REJECTED.

State semantics:
- UNMATCHED: no candidate is established.
- CANDIDATE: one or more candidates require review or policy evaluation.
- MATCHED: the external record is explicitly or policy-validly linked to one canonical entity; this does not merge canonical entities.
- CONFLICTING: competing candidates or source assertions prevent a unique determination.
- REJECTED: a proposed identity correspondence has been explicitly rejected.
- MERGED: reserved for an actual, separately governed canonical entity consolidation with survivor/supersession lineage. Merely approving a candidate and adding an ExternalIdentifier MUST NOT set MERGED.

Candidate and selected-entity relationships must preserve match score, method, evidence, temporal validity and decision provenance. Party-targeting matches require explicit authorized approval unless a separately approved policy expressly permits a deterministic auto-match; no automatic merge is permitted.

### 4.4 KnowledgeConflict

Introduce dea:KnowledgeConflict as a first-class record of contradictory source assertions.

It must identify:
- the canonical subject Entity;
- the property or assertion path in dispute;
- every competing source and value;
- each value's observed time, confidence (if supplied) and evidence;
- conflict state: open, resolved, deferred or overridden;
- resolution value, governing AuthorityPolicy, decision actor and decision time, where resolved.

A conflict resolution MUST preserve all competing source values and evidence. It records the selected value and decision; it does not delete or rewrite the losing claims.

## 5. AuthorityPolicy contract

AuthorityPolicy must be machine-actionable and property-specific.

Each authority assignment must declare:
- ExternalSystem reference;
- property/assertion path;
- weight in the closed interval [0,1];
- applicable entity/profile scope;
- effective interval;
- tie-breaker: highest, newest, most-confident, human or no-write;
- accountable owner and approval reference.

Rules:
- An unlisted source has zero authority for that property.
- Policy scope and effective interval MUST be enforced by runtime resolution, not merely stored.
- A tie with human or no-write disposition MUST NOT be resolved by arbitrary list order.
- The chosen value, policy, approver, time and all losing values remain auditable.

## 6. Temporal and evidence reuse

Use existing canonical patterns rather than introducing a parallel clock or evidence model:

- dea:TemporalInterval supplies the established valid, observed, recorded and effective clock distinctions.
- dea:Evidence, dea:EvidenceSource and dea:EvidenceArtifact supply reusable evidence and source references.
- RelationshipInstance provenance, confidence, evidence and effective-time fields are reused where they fit.
- dea:Provenance retains its current measurement-observation scope and is not repurposed as generic identity provenance.

Every identifier link, resolution decision and conflict decision must preserve valid time, observation/evidence time, record time and decision time where those facts apply. Their values MUST NOT be collapsed into a single created_at timestamp.

## 7. Runtime alignment

The existing runtime/interoperability implementation is the starting point. The implementation tranche must:

1. Align ExternalIdentifier runtime fields and serialization with the accepted canonical schema; resolve the current mismatch between identity.md and the dataclass.
2. Enforce source-scoped identifier uniqueness, temporal non-overlap, identifier reuse and lifecycle in InteropRegistry itself.
3. Validate canonical targets, source references, evidence references and temporal intervals at registry boundaries.
4. Separate MATCHED from MERGED. The current approve_resolution operation must not claim a canonical merge when it only links an external identifier.
5. Enforce AuthorityPolicy scope and effective period, and reject undeclared authority.
6. Fix ExternalProvenanceService.record_external_source so a supplied first-time ExternalSystem is registered before its ExternalIdentifier link is validated; preserve atomic failure semantics.
7. Define and test the persistence boundary for ExternalSystem, ExternalIdentifier, EntityResolution, KnowledgeConflict and AuthorityPolicy. Process-local in-memory lists alone are not a durable identity registry.
8. Keep existing external_references consumers operational through a deterministic compatibility adapter or projection.

## 8. Compatibility and migration boundary

This CR does not migrate catalogue records.

The implementation must provide:
- dual-read compatibility for existing inline external_references on Actor, Stakeholder and EcosystemActor;
- deterministic projection between legacy inline references and canonical ExternalIdentifier records;
- collision reports before any backfill;
- no automatic choice where one legacy reference maps to multiple canonical targets;
- rollback that restores the legacy read path without losing newly recorded source evidence;
- a separately approved migration plan and owner approvals before any catalogue data is rewritten.

No Party record, Actor record, Stakeholder record, EcosystemActor record, DigitalIdentity record or Value Stream mapping is changed by this CR's implementation alone.

## 9. Required conformance scenarios

At minimum, implementation tests must prove:

1. Same identifier text from two different systems does not collide.
2. Identifier scheme/type participates in uniqueness.
3. One canonical Entity can have multiple source-scoped identifiers.
4. One source identifier cannot target two entities over overlapping valid time.
5. Identifier reuse in non-overlapping time preserves prior target history.
6. Missing source, missing canonical target, malformed time and missing required evidence fail validation.
7. Candidate matches do not create ExternalIdentifier links before approval or an explicitly authorized auto-match.
8. MATCHED does not imply canonical entity merge.
9. MERGED cannot be emitted without a separately governed merge operation and lineage record.
10. Conflicting source values remain preserved after resolution.
11. AuthorityPolicy scope and effective period are enforced.
12. Ties requiring human/no-write do not select a value arbitrarily.
13. Party and non-Party canonical targets are both supported.
14. Existing Actor, Stakeholder and EcosystemActor external_references remain readable and writable during the compatibility window.
15. ExternalProvenanceService can register a new source and identifier in the same operation and fails atomically on invalid input.
16. Persistence and restart tests prove that registered identifiers and resolution history are not lost.

## 10. Deliverables

- Normative metamodel source updates and Interoperability Profile.
- Approved entity and relationship definitions with endpoint cardinality and temporal/provenance contracts.
- Generated entity/relationship registries.
- JSON Schemas and all declared generated artifacts.
- Runtime model, registry, provenance and persistence alignment.
- Positive and negative conformance/runtime tests.
- Legacy external_references compatibility adapter and transition tests.
- Version impact, release notes, migration and rollback plan.
- Updated CR-030 evidence matrix and CR-MET-029 AC-07 qualification recommendation.

## 11. Acceptance criteria

AC-01 through AC-09 are accepted by the programme owner as part of the CR-MET-031 decision on 2026-12-26. AC-10 and AC-11 remain implementation/release gates and are not waived.

- [x] AC-01 Interoperability Profile placement and dependencies are accepted.
- [x] AC-02 ExternalSystem and ExternalIdentifier canonical contracts are accepted.
- [x] AC-03 EntityResolution states and the MATCHED/MERGED boundary are accepted.
- [x] AC-04 KnowledgeConflict and evidence-preservation contract is accepted.
- [x] AC-05 AuthorityPolicy representation and enforcement contract are accepted.
- [x] AC-06 Temporal and provenance reuse is accepted.
- [x] AC-07 Existing external_references compatibility contract is accepted.
- [x] AC-08 Runtime persistence and registry integrity contract is accepted.
- [x] AC-09 Normative source, schemas, generated artifacts and conformance scope are accepted.
- [ ] AC-10 Affected runtime/interoperability and catalogue owners approve the implementation plan.
- [ ] AC-11 Release, compatibility window and rollback plan are approved.

## 12. Explicit exclusions

- No changes to Core Entity identity semantics.
- No Party, Actor, Stakeholder, EcosystemActor, DigitalIdentity or Organization record migration.
- No automatic Actor-to-Party conversion.
- No universal identity fields added to domain Information Models.
- No automatic canonical entity merge.
- No changes to the ten CR-VS-09 customer_ref mappings or stage-level actor_refs.
- No credential, authentication or authorization-secret storage.
- No implementation until this CR is accepted and required owners approve the implementation plan.

## 13. Acceptance record

Accepted by the programme owner on 2026-12-26. This authorizes normative implementation subject to AC-10 and AC-11. It does not authorize catalogue migration, Party conversion or changes to existing consumer records.
