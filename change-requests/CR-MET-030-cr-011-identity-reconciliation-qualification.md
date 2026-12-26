# CR-MET-030: CR-011 Identity and Reconciliation Qualification

| Field | Value |
|---|---|
| CR id | CR-MET-030 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Metamodel architecture owner |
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

This is a bounded repository finding. It does not assert that no related implementation exists in any external runtime or integration repository. Such implementations must be located and checked against the canonical contract before AC-07 can be closed.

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
