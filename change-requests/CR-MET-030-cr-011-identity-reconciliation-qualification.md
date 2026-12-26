# CR-MET-030: CR-011 Identity and Reconciliation Qualification

| Field | Value |
|---|---|
| CR id | CR-MET-030 |
| **Owner** | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-26 |
| Scope | Qualify the canonical identity and reconciliation contracts required by CR-MET-029, using CR-011 as the interoperability authority |
| Depends on | CR-011; accepted CR-MET-026; accepted CR-MET-028; accepted CR-MET-029 |
| Change class | Qualification baseline; no normative semantic or runtime implementation |

## 1. Objective

CR-MET-029 requires Party identity to interoperate with the OpenDEA external-identifier and entity-reconciliation mechanism. Its AC-07 cannot be closed until the actual canonical contracts and runtime behaviour are verified.

CR-011 establishes the architectural direction for source-scoped external identifiers, entity resolution, conflict preservation, source authority and evidence retention. This CR narrows the outstanding work to the canonical metamodel contract and the compatibility evidence needed by Party identity.

The objective is not to redesign CR-011 or create a Party-specific identifier bridge. It is to establish whether the CR-011 concepts are implemented, registered, generated, validated and consumable as canonical OpenDEA contracts; where they are not, define the smallest additive implementation tranche.

## 2. Evidence-based gap statement

The dea-metamodel main branch was inspected on 2026-12-26:

- change-requests/CR-011.md defines ExternalIdentifier in §11 (CR-11I), EntityResolution in §12 (CR-11J), reconciliation states in §13 (CR-11K), KnowledgeConflict in §14 (CR-11L), source authority in §15 (CR-11M), AuthorityPolicy in §16 (CR-11N), and evidence preservation in §17 (CR-11O).
- The normative source metamodel/dea-metamodel.yaml contains no canonical entity definitions for ExternalIdentifier, EntityResolution or KnowledgeConflict.
- The generated entity and relationship registries contain no corresponding registrations.
- CR-011 describes these concepts as an implementation sequence (Phase 1 and Phase 2, §64 / CR-11BJ), but their presence as canonical metamodel contracts is not evidenced by the inspected source and generated registries.
- The existing OpenDEAM-to-metamodel identifier map is a legacy identifier cross-reference. It is not an external-identifier or entity-resolution contract.

The finding is therefore a canonical-contract gap, not an absence of executable Phase 1/2 runtime capability. The runtime implementation and its contract mismatches are recorded in §2.1 below. Related implementation outside this repository still requires an owner/pin audit before AC-07 can be closed.


### 2.1 Phase 1/2 executable runtime evidence (D1 preliminary result)

The following implementation is present in the dea-metamodel main branch:

| Surface | Evidence | Observed implementation |
|---|---|---|
| Phase 1 model | runtime/interoperability/model.py | Namespace, ExternalSystem, IntegrationAdapter, SemanticMapping, ExternalIdentifier, Extension and Exchange structures |
| Phase 1 registry | runtime/interoperability/registry.py | In-memory registration for systems, adapters, mappings, external identifier links and extensions |
| Phase 2 model | runtime/interoperability/identity.py | EntityResolution, ResolutionCandidate, ReconciliationState, KnowledgeConflict, ConflictValue, AuthorityPolicy and TieBreaker |
| Phase 2 registry operations | runtime/interoperability/registry.py | reconcile_external, approve_resolution, record_conflict, register_authority_policy and resolve_conflict |
| Phase 1/2 documentation | docs/interoperability/identity.md and related interoperability notes | Describes identity bridge, reconciliation states, conflict preservation and property-specific authority |
| Phase 1/2 tests | tests/runtime/test_interop_foundation.py and tests/runtime/test_interop_identity.py | Tests source registration, adapters, mapping constraints, external identifier linking, candidate matching, conflicts, authority and explicit approval |
| External provenance integration | runtime/provenance/external.py and tests/runtime/test_provenance_external.py | Carries external-source identifiers through evidence, source, assertion and integration-chain projections |

These are real executable runtime artefacts. They must be reused and reconciled; CR-MET-030 must not commission a duplicate identity/reconciliation runtime.

### 2.2 Runtime-to-contract discrepancies requiring resolution

The preliminary source review identified the following discrepancies. These are audit findings, not approved changes:

1. **Canonical registration gap.** ExternalSystem, ExternalIdentifier, EntityResolution, KnowledgeConflict and AuthorityPolicy have runtime representations but no corresponding entity/relationship definitions in the normative metamodel source or generated entity/relationship registries. The appropriate canonical representation may differ by concept; not every runtime dataclass should automatically become a metamodel entity.
2. **ExternalIdentifier shape mismatch.** docs/interoperability/identity.md describes an internal bridge id, sourceState and confidence. The runtime ExternalIdentifier dataclass currently exposes system, identifier, entity, identifier_type, valid_from and valid_to; it has no bridge id, sourceState, confidence, record-time field or attached provenance contract.
3. **Temporal and provenance incompleteness.** ExternalIdentifier carries optional valid_from/valid_to only. EntityResolution carries created_at and evidence references but no explicit valid-time interval or approved_at/decision-time field. The evidence references are not validated by EntityResolution itself. These structures do not yet demonstrate the full valid-time, record-time, evidence-time and decision-time distinctions required by this CR.
4. **Resolution state semantics.** The registry's approve_resolution method changes a resolution to MERGED and adds an ExternalIdentifier link. The inspected method does not perform or persist a canonical graph-entity merge. The meaning of MERGED must therefore be reconciled with CR-011's stated consolidation semantics; linking an external identifier to a canonical entity must not be misrepresented as merging two canonical entities.
5. **Identifier uniqueness and lifecycle.** InteropRegistry.link_external_identifier appends a link after checking canonical entity-id shape and source-system registration, but the inspected method does not itself enforce source-scoped identifier uniqueness, temporal non-overlap, identifier reuse rules or withdrawal/supersession lifecycle. The separate ExternalProvenanceService duplicate check is not a substitute for a single authoritative registry invariant.
6. **Authority scope.** AuthorityPolicy contains a scope field, but the inspected conflict-resolution path selects weights by source and property and does not enforce the policy scope against the conflict subject/type. Policy applicability and effective-period enforcement require qualification.
7. **Conflict and evidence model.** KnowledgeConflict preserves competing values and records detection/resolution times, which is a useful runtime foundation. Its source/value evidence and resolution payload still need to be aligned with canonical Evidence, Source, Assertion and provenance semantics rather than duplicated as an isolated structure.
8. **Persistence and consumer boundary.** The inspected InteropRegistry stores its registries in process-local dictionaries/lists. The audit must establish the intended persistence owner and runtime integration boundary, including how registry state is retained and queried across process restarts and how existing catalogue consumers use external_references.
9. **Legacy consumer shape.** The Actor, Stakeholder and EcosystemActor JSON Schemas each expose external_references as an inline array of objects containing system and identifier. They do not reference the runtime ExternalIdentifier contract. A compatibility/read-write bridge and migration policy are required before replacing or deprecating these fields.
10. **External provenance registration order.** ExternalProvenanceService.record_external_source links the ExternalIdentifier before registering an optional ExternalSystem argument. InteropRegistry.link_external_identifier rejects an unregistered source, so the optional first-time system-registration path fails unless the caller pre-registers the system. Existing tests pre-seed the source and therefore do not exercise this path.

The runtime test files demonstrate useful behavioural coverage, but their existence alone does not prove that all required cases pass in the current main revision or that the runtime structures are conformant with a normative canonical contract. D5 must record actual run evidence and close the uncovered cases.


### 2.3 Existing canonical structures and reuse boundaries (D2 preliminary result)

The current canonical model already provides reusable structures, but none is a complete substitute for the CR-011 identity/reconciliation contracts:

| Existing canonical concept | Reuse potential | Boundary |
|---|---|---|
| dea:Entity | Common identity root for any canonical target, including Party and non-Party entities | Does not represent an external identifier or its source-scoped lifecycle |
| dea:TemporalInterval | Existing valid, recorded, observed and effective time vocabulary | Must be bound to the specific identity/reconciliation assertion; do not reduce the clocks to one timestamp |
| dea:Evidence, dea:EvidenceSource, dea:EvidenceArtifact | Reusable evidence, source and artifact references | EvidenceSource is assessment-profile scoped and does not provide the full ExternalSystem/Adapter integration contract |
| dea:Provenance | Existing measurement-result provenance structure | Its current definition is explicitly 1:1 with MeasurementObservation; it cannot be reused unchanged as generic identity-link provenance |
| dea:Policy, dea:PolicyRule, dea:Authority | Existing governance policy, rule and decision-authority concepts | A source-authority policy requires typed source/property applicability and structured weights/tie-break semantics not currently expressed by the existing Policy schema |
| RelationshipInstance | Existing typed directed relationships with confidence, evidence, asserted_by, provenance and effective time | Does not carry an external identifier value/scheme as a durable independently managed record |

The canonical source contains no generic Assertion or Conflict entity. KnowledgeAsset is not an assertion and MUST NOT be repurposed as one. The current EvidenceSource system_ref is a source reference, not a complete ExternalSystem record with adapter, endpoint, capability, classification and owner semantics.

### 2.4 Proposed contract reconciliation direction (D2/D3 recommendation)

The following is the recommended direction for the follow-on implementation CR. It remains a proposal until the contract decision record is reviewed and accepted.

1. **Dedicated Interoperability Profile.** Introduce a profile depending on Core and the existing Governance and Assessment profiles where their concepts are consumed. Keep interoperability assets out of Core. Resolve profile dependency direction and ownership before registration.
2. **ExternalSystem.** Add as a first-class Interoperability Profile entity because it has independent identity, ownership, classification, lifecycle and integration configuration. Keep EvidenceSource as the evidence-origin concept; link the two where the same source is both an integration system and evidence origin.
3. **ExternalIdentifier.** Add as a first-class, independently addressable identity-link record. It must identify exactly one source system, one source identifier scheme/value and one canonical dea:Entity target for a given valid-time assertion. Enforce source-scoped uniqueness and temporal non-overlap; allow multiple external identifiers for one canonical entity. Do not use the external value as canonical id.
4. **EntityResolution.** Add as a first-class resolution case/decision record with source record identity, candidate canonical entities, method, score/confidence, evidence, state, accountable approver and decision/record times. Party and non-Party entities remain equally eligible targets.
5. **KnowledgeConflict.** Preserve as a first-class conflict record referencing the subject, property and competing source assertions/evidence. A resolution selects or defers a value but never deletes losing assertions/evidence.
6. **AuthorityPolicy.** Prefer a typed specialization/extension of existing Governance Policy and PolicyRule semantics over a disconnected second policy system. The contract must make source/property weights, scope, effective period, tie-breaker and approval machine-actionable. The implementation CR must decide whether a distinct AuthorityPolicy specialization is required or whether a constrained Policy + PolicyRule profile is sufficient.
7. **Evidence and provenance.** Reuse Evidence, EvidenceSource and EvidenceArtifact references. Do not reuse the current MeasurementObservation-specific Provenance entity unchanged. Identity-link and resolution records must bind evidence and preserve valid time, observed/evidence time, recorded time and decision time distinctly using the existing temporal/provenance patterns wherever they fit.
8. **Merge semantics.** Distinguish a confirmed external-identifier match from an actual canonical entity merge. Merely linking an external identifier to an existing entity is MATCHED, not MERGED. MERGED may be emitted only by a separately governed operation that truly consolidates canonical entities and preserves survivor/supersession lineage. The existing runtime approve_resolution method must be reconciled accordingly.
9. **Legacy compatibility.** Keep Actor, Stakeholder and EcosystemActor external_references readable and writable during a defined transition. Provide deterministic projection/dual-read evidence before any schema or catalogue migration; no silent field removal.
10. **Runtime integrity.** Fix the ExternalProvenanceService source-registration ordering defect; centralize duplicate identifier, valid-time overlap, source existence and canonical-target checks in the authoritative registry; enforce AuthorityPolicy scope and effective period.

This direction deliberately avoids making every Phase 1 runtime dataclass a canonical entity. Exchange envelopes and namespace tokens remain serialization/vocabulary constructs unless the detailed contract proves a separate durable identity and lifecycle requirement.

## 3. Binding design constraints

The qualification and any follow-on implementation MUST preserve:

1. OpenDEA canonical entity identifiers remain OpenDEA-issued and stable. An external identifier MUST NOT silently become a canonical identifier.
2. An external identifier is scoped to an identified source system and identifier scheme/type. Identifier text alone is not globally unique.
3. External identifiers are references to source records or identities, not Party identity subjects and not substitutes for Party, Actor or other canonical entities.
4. Entity resolution is an explicit, evidence-bearing determination. Similarity or candidate generation MUST NOT silently merge canonical entities.
5. Candidate, matched, conflicting, rejected and unresolved outcomes MUST remain distinguishable. A merge, where supported, is a separately governed action with preserved lineage and survivorship evidence.
6. Source authority is property- or assertion-specific. A global trusted/untrusted ranking is insufficient.
7. Evidence, source, method, confidence, decision authority, temporal validity and record time MUST remain distinguishable. Valid time MUST NOT be collapsed into transaction/record time.
8. Conflicting source assertions MUST be preserved and addressable; selecting a preferred value MUST NOT erase conflicting evidence.
9. Reconciliation MUST be usable for Party and non-Party entity types without making Party the universal entity root.
10. Existing external_references on Actor, Stakeholder and EcosystemActor remain backward compatible until a separately approved migration contract is qualified.
11. The CR-011 adapter/mapping boundary remains intact. External formats and vendor identifiers do not redefine the canonical model.
12. No automatic Actor-to-Party conversion, Party inference, catalogue migration or identifier rewrite is authorized by this CR.

## 4. Required contract surface

The qualification must locate and evaluate the following conceptual contracts. These are requirements for review, not pre-approval of final entity IDs, relationship IDs, attributes or serialization.

### 4.1 External identifier

The contract must establish source-system identity and, where required, source-system version or namespace; identifier value and identifier type/scheme; the canonical entity reference; validity interval and record/observation time as distinct temporal facts; provenance/evidence for assignment, verification, withdrawal and supersession; uniqueness scope, collision handling and lifecycle; and whether one canonical entity may carry multiple identifiers from one source or an identifier may be reused by a source over time.

The design must explicitly resolve whether ExternalIdentifier is a first-class entity, a typed assertion, or another existing canonical pattern. It MUST NOT assume an entity shape merely because CR-011 uses the noun ExternalIdentifier.

### 4.2 Entity resolution

The contract must establish the subjects or candidate entity references being compared; resolution case identity and lifecycle; match method, evidence set and confidence representation; decision state and accountable authority; explicit distinction between candidate match, confirmed correspondence, conflict, rejection and unresolved status; temporal and provenance semantics; and merge/survivorship semantics, if merge is in scope, including lineage and reversibility.

Resolution must not conflate identity equivalence with relationship, composition, succession, representation or common ownership.

### 4.3 Conflict and source authority

The contract must establish how contradictory source assertions are represented without overwriting one another, and how authority policies apply to specific properties or assertion classes.

The review must determine whether CR-011's proposed KnowledgeConflict and AuthorityPolicy require canonical entities, relationship/assertion patterns, controlled vocabularies, or existing provenance structures. Avoid introducing parallel generic constructs if the existing assertion/evidence model can carry the semantics without loss.

### 4.4 Temporal and provenance contract

Inspect the current canonical temporal and provenance patterns and document the exact reusable structures. At minimum, distinguish:
- valid time: when the external identity correspondence or resolution is true in the represented domain;
- transaction/record time: when OpenDEA received or recorded the assertion;
- evidence time: when the source evidence was observed or produced;
- decision time: when an authorized resolution decision was made.

Do not invent new timestamp fields before auditing the existing temporal and provenance contract.

## 5. Compatibility audit

The implementation team must produce a traceable audit covering:

| Surface | Required evidence |
|---|---|
| CR-011 source | Exact clauses and phase commitments governing identifiers, resolution, conflict, authority and evidence |
| Normative metamodel | Entity/relationship/profile definitions and semantic IDs |
| Registries | Generated entity and relationship registration, with deterministic regeneration |
| Schemas | Identifier, resolution, evidence and relationship validation contracts |
| Runtime | Create/read/update/query and lifecycle behaviour; no silent merge; conflict retention |
| Existing consumers | Actor, Stakeholder, EcosystemActor and other external_references usage |
| Generated artifacts | Pydantic, TypeScript, SQLite, TTL, specification and other declared outputs |
| Conformance | Positive, negative, temporal, provenance, collision and backward-compatibility tests |
| Release | Versioning, migration, compatibility window and rollback evidence |

Each row must identify the repository/path, version or commit, test evidence, owner and disposition. A prose assertion that a capability exists is not sufficient.

## 6. Minimum conformance scenarios

A follow-on implementation must demonstrate:

1. Two different source systems may use the same identifier string without collision.
2. One source identifier can be linked to a canonical entity with explicit evidence and temporal validity.
3. One canonical entity may have multiple source-scoped identifiers.
4. A source identifier reused for a different subject in a later period does not rewrite historical correspondence.
5. A candidate match remains non-authoritative until an authorized resolution decision is recorded.
6. A rejected match remains distinguishable from an unresolved candidate.
7. Conflicting source assertions remain queryable after an authority decision.
8. A resolution decision records method, evidence, confidence where applicable, authority and decision time.
9. A merge, if supported, preserves source and canonical lineage and does not silently destroy either record's history.
10. Party and non-Party canonical entities can participate without Party-specific special cases.
11. Existing Actor/Stakeholder/EcosystemActor external-reference consumers continue to function throughout any approved compatibility window.
12. Invalid source references, duplicate scoped identifiers, missing provenance and malformed temporal intervals fail conformance.

## 7. Deliverables and sequencing

**D1 — Repository and runtime evidence audit.** Locate all implementations claimed by CR-011 Phase 1/2, including repositories outside dea-metamodel. Establish exact source paths, release pins, generated artifacts, consumers and owners.

**D2 — Canonical contract reconciliation.** Compare those implementations with the normative source and decide which semantics are already satisfied, absent or inconsistent. Reuse existing canonical temporal, provenance, assertion and entity-reference patterns where possible.

**D3 — Contract decision record.** Resolve entity-versus-assertion representation, relationship direction, cardinality, identifier uniqueness/reuse, resolution state machine, confidence, conflict representation, authority scope and temporal/provenance payload. Record alternatives and rationale.

**D4 — Follow-on implementation CR.** If canonical gaps remain, prepare a separate implementation CR with exact semantic IDs, profile placement, schema/runtime changes, generated outputs, version impact and test plan. No implementation is included in this qualification CR.

**D5 — Compatibility qualification.** Execute the conformance scenarios and verify all existing consumers. Publish the evidence matrix and owner disposition.

**D6 — AC-07 closure recommendation.** Submit a traceable compatibility conclusion to CR-MET-029. AC-07 may be marked complete only after canonical contracts and runtime/consumer compatibility are demonstrated and approved.

## 8. Acceptance criteria

- [ ] AC-01 CR-011 source clauses and phase commitments are mapped to exact implementation evidence.
- [ ] AC-02 All relevant implementation repositories, source paths, release pins and owners are identified.
- [ ] AC-03 ExternalIdentifier representation, scope, uniqueness, temporal semantics and provenance are decided.
- [ ] AC-04 EntityResolution lifecycle, evidence, confidence, authority and non-merge semantics are decided.
- [ ] AC-05 Conflict preservation and property-specific source authority are qualified against existing canonical patterns.
- [ ] AC-06 Existing Actor, Stakeholder and EcosystemActor external-reference consumers are inventoried and compatibility-tested.
- [ ] AC-07 Positive/negative conformance scenarios pass against the canonical contract and runtime.
- [ ] AC-08 Generated registries, schemas and runtime artifacts are reproducible and consistent with normative source.
- [ ] AC-09 Compatibility, versioning, migration and rollback dispositions are approved.
- [ ] AC-10 Evidence is reviewed by the metamodel and runtime/interoperability owners.
- [ ] AC-11 A traceable AC-07 closure recommendation is recorded in CR-MET-029.

## 9. Explicit exclusions and safeguards

This CR does not add or modify any entity, relationship, profile, vocabulary, schema or generated artifact; assert that the CR-011 Phase 1/2 implementation is wholly absent from every repository; define final canonical IDs or prematurely select entity versus assertion representation; migrate external_references or any catalogue record; alter Party, Actor, Stakeholder, EcosystemActor, DigitalIdentity or Organization records; authorize automatic identity matching, merge or survivorship decisions; or close CR-MET-029 AC-07, AC-10, AC-11, AC-12 or AC-13.

## 10. Decision requested

Approve this qualification scope and its ordered deliverables. Approval authorizes the evidence audit, contract reconciliation and preparation of a separate implementation CR if needed. It does not authorize normative implementation or catalogue migration.

The accepted CR-MET-029 baseline remains binding. All Party implementation and migration gates remain in force until the relevant acceptance criteria are evidenced and approved.
