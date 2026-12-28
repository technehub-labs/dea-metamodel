# Party Identity Cross-Catalogue Migration Plan

| Field | Value |
|---|---|
| Plan | Party Identity Cross-Catalogue Migration Plan |
| Authority | Accepted CR-MET-028 D1-D9, CR-MET-029 baseline and CR-MET-031 interoperability contract; CR-MET-031 persistence and legacy-compatibility qualification remains open |
| Status | Draft for affected-owner review |
| Date | 2026-12-25 |
| Scope | Coordinated transition of Party identity, participation capacities, served-party references, DigitalIdentity subjects and dependent Information Models |

## 1. Purpose and control

This plan coordinates the consumer changes required by the accepted Party identity architecture. It is a planning and impact-assessment artefact, not authorization to migrate records.

The current canonical state remains authoritative until consumer-specific plans are accepted, outstanding interoperability qualification is complete, and the coordinated release order is agreed. Existing IDs, lifecycle states, source references and temporal histories MUST be preserved. No record is converted solely from its display name, archetype label or current reference target.

## 2. Current-state baseline

The current Value Streams CR-VS-09 transition populated exactly ten `customer_ref` mappings against six Actor archetype records. These references resolve technically, but that does not prove that the referenced records are valid Party identity subjects or valid served-party targets.

The six Actor records are preserved as-is:

| Actor archetype | Canonical ID | Initial semantic disposition for review |
|---|---|---|
| Customer | `actors:actor-customer-dsay5c` | Candidate served Party only when the real person/legal organization/collective is evidenced; customer status is not Actor performance. |
| Supplier | `actors:actor-supplier-w3p9p8` | Candidate served Party only when the actual trading party is evidenced; supplier status is not performer capacity. |
| Employee | `actors:actor-employee-mxc2nv` | Candidate Person Party where the person is actually represented; employment and performer assertions remain separate. |
| Internal Asset Custodian | `actors:actor-internal-asset-custodian-z7xx8v` | Requires record-level determination: person/team identity, stewardship capacity, responsibility definition or a non-Party reference. No automatic Party or Role conversion. |
| Market Segment | `actors:actor-market-segment-qzpgu2` | Market classification/segment, not Party by default. Requires a typed non-Party served-subject treatment unless evidence establishes an independently identifiable collective. |
| Governance Stakeholder | `actors:actor-governance-stakeholder-yxf6cd` | Candidate Person, LegalOrganization or CollectiveBody only where actual subject is evidenced; governance perspective remains a separate Stakeholder capacity. |

No record is renamed, deleted, re-keyed, migrated or reclassified by this plan.

## 3. Ten existing served-party mappings

These mappings remain frozen during design and implementation:

| # | Value Stream | Current served-party archetype | Current reference |
|---:|---|---|---|
| 1 | Order to Cash | Customer | `actors:actor-customer-dsay5c` |
| 2 | Issue to Resolve | Customer | `actors:actor-customer-dsay5c` |
| 3 | Contract to Renewal | Customer | `actors:actor-customer-dsay5c` |
| 4 | Return to Credit | Customer | `actors:actor-customer-dsay5c` |
| 5 | Procure to Pay | Supplier | `actors:actor-supplier-w3p9p8` |
| 6 | Hire to Retire | Employee | `actors:actor-employee-mxc2nv` |
| 7 | Acquire to Retire | Internal Asset Custodian | `actors:actor-internal-asset-custodian-z7xx8v` |
| 8 | Concept to Launch | Market Segment | `actors:actor-market-segment-qzpgu2` |
| 9 | Plan to Forecast | Governance Stakeholder | `actors:actor-governance-stakeholder-yxf6cd` |
| 10 | Record to Report | Governance Stakeholder | `actors:actor-governance-stakeholder-yxf6cd` |

The final transition table must add, for every mapping: source evidence, subject identity decision, Party ID if justified, non-Party subject type if applicable, new reference field/relationship, legacy compatibility treatment, approving owner and qualification evidence. No target value is pre-populated in this draft.

## 4. Catalogue impact and required owner decisions

| Repository / domain | Required work | Approval evidence |
|---|---|---|
| `dea-metamodel` | Identity Profile, Party forms, Organization association, capacity links, DigitalIdentity subject and Party served-subject relationship; schemas, registries, projections and tests. | Accepted CR-MET-029 and implementation PRs. |
| `dea-catalog-actors` | Record-by-record disposition of six archetypes; distinguish actual performers from Party identity and other classifications; preserve stable IDs and history. | Actor catalogue CR and owner-approved disposition table. |
| `dea-catalog-value-streams` | Replace ambiguous served-party target with typed served-subject reference; preserve all ten mappings through transition; do not infer stage-level Actor references. | Value Streams CR, ten-row mapping approval and validator qualification. |
| Stakeholders catalogue | Establish Party grounding where evidenced; preserve Stakeholder as participation capacity. | Catalogue CR and record-level evidence. |
| Ecosystem Actors catalogue | Establish Party grounding where evidenced; preserve active exchange capacity. | Catalogue CR and record-level evidence. |
| Digital Identities catalogue | Inventory all records; classify Party versus non-party Actor subjects; implement one-subject-per-valid-assertion contract. | Catalogue CR and subject inventory. |
| Party-Relationship Information Models | Assess each of the nine models for domain-specific Party reference need; avoid generic ID field propagation. | Nine-model impact matrix and domain-owner approvals. |
| CR-011 interoperability/runtime | Reuse ExternalIdentifier and EntityResolution contracts; preserve source authority, confidence, evidence and conflicts. | Runtime compatibility evidence and conformance tests. |


## 4.1 Owner-review package inventory (2026-12-26)

The affected-owner package inventory has been checked against the live organization repositories and catalogue registers. The review packages below are prepared for owner disposition; they do not request or imply data migration approval.

| Review domain | Repository / allocation | Current verified population | Package required |
|---|---|---|---|
| Metamodel architecture | technehub-labs/dea-metamodel | CR-MET-029 and CR-MET-031 accepted; CR-MET-031 initial implementation merged as PR #246; post-merge CI green | Architecture baseline accepted. Remaining CR-MET-031 persistence/legacy-compatibility qualification is tracked in [issue #247](https://github.com/technehub-labs/dea-metamodel/issues/247). |
| Actors | dea-catalog-actors | 9 canonical Actor records; 6 are in this migration's review set; 1 open CR | [Owner review issue #30](https://github.com/technehub-labs/dea-catalog-actors/issues/30): approve the six record-level identity/capacity dispositions and preserve all nine IDs and lifecycle histories. |
| Value Streams | dea-catalog-value-streams | 111 canonical ValueStreams; 14 open CRs; CR-VS-09 has ten approved customer_ref mappings | [Owner review issue #28](https://github.com/technehub-labs/dea-catalog-value-streams/issues/28): approve the typed served-subject contract and exact ten-row transition table; preserve stage-level actor_refs as a separate concern. |
| Stakeholders | dea-catalog-stakeholders | 12 canonical records; 11 retired records; 23 entities total; 1 open CR | [Owner review issue #29](https://github.com/technehub-labs/dea-catalog-stakeholders/issues/29): review the complete canonical and retired population for Party grounding, preserving retired identity/history and Stakeholder capacity semantics. |
| Ecosystem Actors | No dedicated catalogue repository is allocated or present in the current technehub-labs repository inventory. The metamodel registry has catalog_repo: null for dea:EcosystemActor. dea-catalog-ecosystem-platforms is an EcosystemPlatform catalogue, not an EcosystemActor catalogue. | No canonical EcosystemActor catalogue population is registered in a dedicated repository. | [Governance issue #76](https://github.com/technehub-labs/dea-governance/issues/76): resolve catalogue allocation and delegated approval authority before a record-level review can be issued. Do not substitute Actors, Stakeholders or EcosystemPlatforms. |
| Digital Identities | dea-catalog-digital-identities | 0 canonical records; 0 entities; 1 open CR | [Owner review issue #4](https://github.com/technehub-labs/dea-catalog-digital-identities/issues/4): approve the subject contract and empty-catalogue readiness; no record migration is required in the current population. |
| Information Models | dea-catalog-information-models | 74 canonical InformationModel records; 0 open CRs | [Owner review issue #15](https://github.com/technehub-labs/dea-catalog-information-models/issues/15): review the nine Party-Relationship Information Models listed in §5.1; do not generalize changes to the other 65 models. |

The catalogue registers declare TechNeHub Labs as repository owner for the existing catalogue repositories. This is the recorded repository-level ownership basis; it does not by itself establish an individual delegated record-approval authority. Each review package must name its authorized reviewer/approver or record the missing delegation before approval is treated as complete.

### Package A — Actors catalogue

Review exactly these six existing Actor records:

| Actor | Canonical ID | Required owner disposition |
|---|---|---|
| Customer | actors:actor-customer-dsay5c | Identify whether the record is only a served-party archetype, an actual performer, or both in distinct assertions; Party grounding only where a real identity subject is evidenced. |
| Supplier | actors:actor-supplier-w3p9p8 | Distinguish trading-party identity from any performer capacity; require source evidence for Party grounding. |
| Employee | actors:actor-employee-mxc2nv | Distinguish the person identity from employment and performer capacity; Party Person grounding only where the record represents an actual person. |
| Internal Asset Custodian | actors:actor-internal-asset-custodian-z7xx8v | Decide whether it denotes a person/team, stewardship capacity, responsibility definition or non-Party subject; no automatic Actor/Role/Party conversion. |
| Market Segment | actors:actor-market-segment-qzpgu2 | Confirm classification/segment semantics and define a typed non-Party served-subject disposition unless independent collective identity is evidenced. |
| Governance Stakeholder | actors:actor-governance-stakeholder-yxf6cd | Separate actual identity subject from Stakeholder governance capacity; Party form only where the real subject is evidenced. |

The owner response must provide a disposition and evidence reference for each row. It must not rename, re-key, retire or rewrite the six Actor records as part of the review response.

### Package B — Value Streams catalogue

The owner must review exactly the ten mappings recorded in §3 and the merged CR-VS-09 implementation. Required decisions:
- confirm that each current Actor reference is only the legacy served-subject pointer, not proof of Party identity;
- approve the typed Party/non-Party served-subject field or relationship once CR-MET-031/CR-MET-029 implementation is accepted;
- approve a row-by-row target and evidence disposition before any write;
- retain the ten current mappings during the compatibility window;
- do not populate stage-level actor_refs from customer_ref or its successor.

The ten rows are not expanded to the other 101 ValueStreams without separate evidence and approval.

### Package C — Stakeholders catalogue

The owner must inventory all 12 canonical and 11 retired Stakeholder records. For each record, identify:
- whether it denotes an independently identifiable Party and, if so, which Party form is evidenced;
- the separate Stakeholder participation-capacity assertion and its context;
- any external identifiers and evidence source;
- whether the record remains canonical, retired or otherwise unchanged;
- any domain-specific or privacy/access restrictions.

Retired records remain in the review population for identity continuity and history; they are not silently reactivated or migrated.

### Package D — Ecosystem Actors catalogue allocation

This package is blocked by the absence of a dedicated catalogue allocation. The owner decision must first establish:
- whether EcosystemActor records are to be governed in a dedicated catalogue or an explicitly designated existing repository;
- the accountable catalogue owner and record-approval authority;
- the canonical ID namespace, schema, validation and release receiver;
- the relationship with the distinct Stakeholder and Actor catalogues.

No new repository, record population, or reallocation is created by this migration plan. The absence of a dedicated catalogue is a governance/allocation issue, not evidence that EcosystemActor is interchangeable with another entity.

### Package E — Digital Identities catalogue

The current catalogue has zero canonical records and zero entities. Its review is therefore a contract/readiness review, not a record-by-record migration. The owner must approve:
- one subject per valid DigitalIdentity subject assertion;
- eligible subject types Party or non-Party Actor;
- no direct Stakeholder or EcosystemActor subject;
- multiple DigitalIdentity records may represent one Party or Actor;
- reassignment to a different subject requires a new DigitalIdentity record and retained history;
- schema, validator and bootstrap readiness once the normative metamodel contract is accepted.

### Package F — Information Models

The nine models explicitly in the Party & Relationship domain review set are:

| Information Model | Canonical ID |
|---|---|
| Candidate Party | dea:information-model-candidate-party-s8q2mk |
| Citizen | dea:information-model-citizen-2xqsse |
| Employee | dea:information-model-employee-phbzym |
| Member | dea:information-model-member-vbxqke |
| Partner | dea:information-model-partner-cfhqx9 |
| Patient | dea:information-model-patient-w8ry62 |
| Party Credential | dea:information-model-party-credential-kaqfq8 |
| Subscriber | dea:information-model-subscriber-muj94k |
| Supplier | dea:information-model-supplier-g7m7fu |

For each model, the owner must classify the modeled subject and decide whether a Party reference is genuinely required, whether the model remains a domain-specific Business Object information contract, and how evidence, temporal context, privacy and backward compatibility are handled. No universal partyId/personId/organizationId field is added by default.

The broader Information Models catalogue also contains other models tagged to Party & Relationship or chain-party-lifecycle, including Consent Record, Offboarding Plan, Onboarding Program and SIM Profile. These are not silently added to the nine-model approval set; if the model-content audit finds a direct dependency on Party identity, record it as an additional impact and obtain a separate owner disposition. Customer Information Model is tagged to the Customer domain and is likewise not silently substituted into the nine-model set.


## 5. Nine Information Model assessment

Each of the nine Party-Relationship Information Models must be reviewed independently. The review must identify:
- the domain fact represented by the model;
- whether the subject is a Party, a participation capacity, an organizational structure, or a domain-specific Business Object;
- whether a canonical Party reference is needed;
- whether the relationship belongs in the shared metamodel or remains domain-local;
- whether the current fields and identifiers are source-specific or canonical;
- data minimization, privacy and access-control implications;
- backward compatibility and consumer dependencies.

No model receives a `partyId`, `personId` or `organizationId` field by default. A model with no genuine identity requirement records a no-change disposition.


### 5.1 Initial nine-model content audit

The nine model artifacts were inspected directly in dea-catalog-information-models on 2026-12-26. Each is a conceptual InformationModel for a distinct canonical Business Object. The current model artifacts expose only their own model-specific identifier, display name, lifecycle state and ECF classification. They do not define a generic party_ref, person_ref, organization_ref, actor_ref or stakeholder_ref attribute. Their InformationModel-to-BusinessObject represents relationship is model metadata, not a Party identity assertion.

| Information Model | Canonical ID | Domain role / chain stage | Initial impact disposition |
|---|---|---|---|
| Candidate Party | dea:information-model-candidate-party-s8q2mk | Party object; party-lifecycle / conceive | Retain as a candidate/staging Business Object. It is not the universal Party identity root. No generic Party reference is currently present. |
| Citizen | dea:information-model-citizen-2xqsse | Party object; party-lifecycle / operate | Retain citizen-domain attributes and identity context. A Citizen may be grounded in a Party only through a separately approved relationship; its model ID is not a Party ID. |
| Employee | dea:information-model-employee-phbzym | Party object; party-lifecycle / operate | Retain employment-domain subject semantics. Person identity, employment relationship and Actor performer capacity remain separate; no generic Person/Party field is currently present. |
| Member | dea:information-model-member-vbxqke | Party object; party-lifecycle / operate | Retain membership-domain subject semantics. Membership is a relationship/context, not a universal identity. No generic Party reference is currently present. |
| Partner | dea:information-model-partner-cfhqx9 | Party object; party-lifecycle / operate | Retain partner-domain subject semantics. Partner status/relationship must not be collapsed into Party identity or Actor capacity. No generic Party reference is currently present. |
| Patient | dea:information-model-patient-w8ry62 | Party object; party-lifecycle / operate | Retain patient-domain subject semantics. Patient is a domain role/context; any Party grounding must be separately justified and governed. No generic Party reference is currently present. |
| Party Credential | dea:information-model-party-credential-kaqfq8 | Technology-control object; entity-support / activate | Treat as a supporting credential object, not as a Party identity. If association to a Party is required, model the issuance/possession relationship with explicit domain semantics; do not make the credential itself the Party. |
| Subscriber | dea:information-model-subscriber-muj94k | Party object; party-lifecycle / operate | Retain subscriber-domain subject semantics. Subscription/service relationships remain distinct from Party identity. No generic Party reference is currently present. |
| Supplier | dea:information-model-supplier-g7m7fu | Party object; party-lifecycle / operate | Retain supplier-domain subject semantics. Supplier trading-party identity may be grounded in a Party, but supplier role/classification and Actor performer capacity remain distinct. No generic Party reference is currently present. |

**Initial recommendation:** no changes to the nine conceptual Information Model attribute sets are justified by the current artifacts alone. Preserve their domain-specific identifiers and semantics. Where an actual Party identity association is needed, prefer a typed relationship or explicit domain reference with temporal/provenance semantics, approved by the Information Model owner. Do not add generic identity fields as a blanket enrichment.

This is an architecture-level initial disposition, not final owner approval. Each model owner must confirm the subject semantics, any runtime/API dependencies and whether the relationship belongs in the shared metamodel or the domain model.

The following models are tagged to the broader Party & Relationship domain but are outside the nine-model CR-MET-026/028 approval set: Consent Record, Offboarding Plan, Onboarding Program and SIM Profile. They remain adjacent-impact candidates, not silently added to the nine. The Customer Information Model is scoped to the separate Customer domain. Any direct Party dependency discovered in those models requires a separately recorded impact and owner disposition.

## 6. Compatibility and release sequence

The intended order is:

1. **Baseline and approval:** accept CR-MET-029 and all owner-specific transition plans. Freeze the exact current-state snapshots and hashes.
2. **Metamodel implementation:** add the Identity Profile and approved normative contracts; generate all projections; pass conformance tests. Publish a versioned metamodel release.
3. **Consumer dual-read preparation:** update consumer validators and schemas to understand both legacy references and the new typed subject contract. Do not switch canonical writes yet.
4. **Identity catalogue preparation:** create or reconcile Party records only from approved evidence; link capacity records with temporal/provenance-bearing assertions. Preserve old IDs.
5. **Value Streams transition:** add the new served-subject references and migrate each of the ten rows only after record-level approval. Keep legacy references during the compatibility window. Do not populate stage-level `actor_refs` from served-party mappings.
6. **Other catalogue transitions:** Stakeholders, Ecosystem Actors and Digital Identities migrate in coordinated, independently reviewable PRs.
7. **Information Model alignment:** apply only the nine approved domain-specific changes.
8. **Qualification and cutover:** prove semantic target validity, referential integrity, temporal/provenance conformance, snapshot reproducibility and consumer behavior. Retire legacy fields only after every dependent consumer confirms cutover.

No phase may leave a consumer on a schema that cannot interpret the currently published data. The final release order, compatibility-window duration and rollback trigger must be agreed by affected owners before cutover.

## 7. Qualification gates

The coordinated qualification must prove:

- All canonical Party IDs are unique and OpenDEA-issued.
- No source-system identifier is adopted as canonical identity.
- Party forms conform and are disjoint under the approved rule.
- Capacity links preserve optional Actor grounding and support composite Actors.
- Stakeholder and EcosystemActor remain distinct.
- DigitalIdentity has one subject per valid assertion, with Party and non-party Actor eligibility.
- Organization structural semantics are unchanged.
- All ten served-party rows have an explicit approved Party or non-Party disposition.
- All six Actor records preserve IDs and lifecycle history.
- Stage-level performer references remain independent of served-party references.
- All nine Information Models have a documented disposition.
- Vendored snapshots retain provenance and exact-set qualification during compatibility.
- Rollback restores the prior consumer contract without deleting or rewriting historical assertions.

## 8. Rollback and audit

Rollback MUST be non-destructive. It may restore consumer read/write behavior to the legacy contract during the approved compatibility window, but it MUST NOT:
- delete Party or capacity assertions;
- rewrite canonical IDs;
- overwrite temporal history;
- erase source evidence or reconciliation conflicts;
- convert unresolved records into inferred identities.

Every migration PR must record source and target snapshots, mapping evidence, validator output, approval references and rollback instructions.

## 9. Owner approval register

| Owner / domain | Decision required | Status |
|---|---|---|
| Metamodel architecture | Approve CR-MET-029 implementation contract and semantic scope. | Accepted (CR-MET-029 and CR-MET-031); no catalogue migration authorization. |
| Actors catalogue | Approve six-record disposition and capacity transition. | Requested — [issue #30](https://github.com/technehub-labs/dea-catalog-actors/issues/30); owner response pending. |
| Value Streams catalogue | Approve served-subject contract and ten-row mapping plan. | Requested — [issue #28](https://github.com/technehub-labs/dea-catalog-value-streams/issues/28); owner response pending. |
| Stakeholders catalogue | Approve Party grounding and capacity transition. | Requested — [issue #29](https://github.com/technehub-labs/dea-catalog-stakeholders/issues/29); owner response pending. |
| Ecosystem Actors catalogue | Approve Party grounding and capacity transition. | Blocked — allocation and delegated authority decision required in [issue #76](https://github.com/technehub-labs/dea-governance/issues/76). |
| Digital Identities catalogue | Approve subject eligibility and record migration plan. | Requested — [issue #4](https://github.com/technehub-labs/dea-catalog-digital-identities/issues/4); owner response pending. |
| Information Models | Approve nine-model impact dispositions. | Requested — [issue #15](https://github.com/technehub-labs/dea-catalog-information-models/issues/15); model-level dispositions pending. |
| Runtime / interoperability | Verify CR-011 reuse and runtime compatibility. | Open — [CR-MET-031 completion qualification issue #247](https://github.com/technehub-labs/dea-metamodel/issues/247); durability and legacy adapter qualification remain outstanding. |
| Release / rollback authority | Approve compatibility window, coordinated version sequence, qualification evidence and non-destructive rollback. | Pending — [dea-release-package issue #2](https://github.com/technehub-labs/dea-release-package/issues/2); approval follows affected-owner decisions and CR-MET-031 compatibility qualification. |

## 10. Explicit hold points

Until the required approvals are recorded:
- no normative metamodel entity or relationship is added;
- no catalogue record is migrated or re-keyed;
- no served-party mapping is changed;
- no stage-level Actor reference is populated from served-party data;
- no DigitalIdentity subject is inferred;
- no domain Information Model receives a generic identity field.
