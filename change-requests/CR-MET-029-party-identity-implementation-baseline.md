# CR-MET-029: Party Identity Profile and Normative Implementation Baseline

| Field | Value |
|---|---|
| CR id | CR-MET-029 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Accepted |
| Date | 2026-12-25 |
| Scope | Normative implementation contract for Identity Profile, Party forms, party-capacity links, Organization association, DigitalIdentity subject semantics and served-party references |
| Depends on | Accepted CR-MET-026; accepted CR-MET-028; implemented CR-MET-025; ADR-002; ADR-003; ADR-013; CR-011 |
| Companion plan | [Party Identity Cross-Catalogue Migration Plan](../docs/party-identity-migration-plan.md) |
| Change class | Accepted normative semantic baseline; implementation gated by owner approvals and conformance qualification |

## 1. Objective and decision boundary

This CR translates the accepted architecture direction in CR-MET-028 into a reviewable normative implementation baseline. It proposes the entity, relationship, schema, profile, registry, generated-artifact and conformance contracts required to establish Party as the cross-domain identity anchor.

CR-MET-028 D1-D9 are accepted. This CR does not reopen those decisions. It resolves or explicitly identifies the implementation-level choices that D1-D9 reserved.

**Acceptance record (2026-12-26):** The metamodel architecture owner approved Sections 3-13 as the implementation baseline, including the party-form disjointness rule, Organization association direction, many-to-many temporal/provenance capacity links, DigitalIdentity subject and reassignment rules, and separate Party served-subject relationship direction. This acceptance authorizes the coordinated implementation planning and owner-review tranche. It does not waive the remaining CR-011 compatibility verification, conformance qualification, affected-owner approvals, or release and rollback gates. No normative source, schema, registry, generated artifact, catalogue record, identifier or consumer reference is changed by this acceptance record.

## 2. Normative invariants

The implementation MUST preserve:

1. Party identifies a real-world identity subject; participation capacity is a separate assertion.
2. Actor remains a performer. Actor is not a synonym or subtype of Party.
3. Role remains a responsibility definition. Actor fulfils Role through the existing temporal, provenance-required `dea:fulfills` relationship (CR-MET-025).
4. Stakeholder and EcosystemActor remain distinct participation-capacity entities.
5. Core `dea:Organization` remains a structural concept and is not redefined as legal identity.
6. DigitalIdentity remains a digital representation, not the identity root, credential or authenticator.
7. External identifiers remain governed, source-scoped references under CR-011; they do not replace canonical OpenDEA identifiers.
8. Existing records and references are not reclassified by name, archetype, endpoint resolution or inference alone.
9. Stage-level performer references remain distinct from Value Stream served-party references.
10. No universal identity fields are added to domain Information Models without domain-specific justification and approval.

## 3. Identity Profile

Create a cross-cutting profile:

- Profile identifier: `dea:identity`
- Name: OpenDEA Identity Profile
- Dependency: `dea:core`
- Scope: identity subjects and identity-to-capacity associations.
- It MUST NOT redefine Core or take ownership of Actor, Organization, Role, Stakeholder, EcosystemActor or DigitalIdentity.
- The Ecosystem Profile may declare a dependency on Identity Profile for its Party-capacity associations. The Data Profile may declare the same dependency for DigitalIdentity subject semantics. Other profiles declare it only where they consume Party identity.

The Identity Profile owns Party and its party-form specializations. It does not own the existing capacity entities.

## 4. Party entity family

### 4.1 Abstract Party

Add abstract `dea:Party` as an Identity Profile entity.

Definition: **An independently identifiable real-world person or collective subject that can hold one or more participation capacities in an enterprise context.**

Party is the identity anchor only. It does not imply performance, stakeholder status, value exchange, role fulfilment, organizational structure, credential ownership or legal registration.

The Party schema MUST inherit the common Entity contract and require the normal canonical `id`, `type`, `name` and `version` fields in accordance with the repository's current entity schema conventions. Its canonical ID is OpenDEA-issued and stable. Name, email, registration number and external-system identifier MUST NOT be identity keys.

### 4.2 Party forms

Add the following specializations:

| Type | Definition | Boundary |
|---|---|---|
| `dea:Person` | A natural human person who is independently identifiable. | Not an Actor assignment, employment status, Role or DigitalIdentity. |
| `dea:LegalOrganization` | An organization recognized as a legal person or legal entity under an applicable jurisdiction. | Not the Core structural `dea:Organization`. |
| `dea:CollectiveBody` | An independently identifiable collective whose members act or are represented as a collective, and which does not itself have separate legal personality. | Not automatically a team Actor, OrganizationalUnit, market segment or informal grouping. |

**Party-form rule:** these three forms are disjoint for a given identity subject and valid-time interval. A legally constituted association is represented as LegalOrganization, not simultaneously as CollectiveBody. Its membership or collective character may be represented through domain relationships, not overlapping identity classifications. If the same real-world collective later acquires legal personality, model the legal-status transition with temporal/provenance evidence and preserve identity continuity only where the legal and domain evidence establishes continuity; otherwise create a new Party and an explicit succession/continuity assertion under a separately approved contract.

Do not add jurisdiction-specific registration attributes or a universal legal-identifier field in this tranche. Jurisdictional identifiers use CR-011 reconciliation.

### 4.3 Common and specialized attributes

Party and its forms MUST remain lean. They may carry descriptive attributes only where those attributes are identity-domain facts, not copies of domain records.

- Party: canonical identity, preferred display name, description, lifecycle and metadata under the shared Entity contract.
- Person: no universal date-of-birth, national-ID, contact or demographic requirement in this CR.
- LegalOrganization: no universal registration number, tax ID, jurisdiction or incorporation-date requirement in this CR.
- CollectiveBody: no universal membership roster or governance model in this CR.

Sensitive personal attributes are explicitly out of scope. Domain catalogues retain their own governed information models and access controls.

## 5. Legal identity and structural Organization

Preserve `dea:Organization` unchanged.

**Proposed relationship:** `dea:has-legal-identity`, source `dea:Organization`, target `dea:LegalOrganization`.

Semantics: a structural organizational unit or arrangement is legally constituted by, legally operated through, or legally attributable to the referenced legal organization, as asserted for a defined context and period. The relation is not a containment or ownership shortcut.

Proposed contract:

- Source cardinality: `0..*`; target cardinality: `0..*`.
- Temporal: required.
- Provenance: required.
- Multiple legal organizations may be associated with one structural Organization, and one LegalOrganization may be associated with multiple structural Organizations, where evidence supports the arrangement.
- The relationship MUST carry a typed relationship context distinguishing legal constitution, operation, representation or attribution. The final controlled vocabulary and whether these distinctions require separate relationship types must be confirmed during implementation review.
- No inference from matching names, addresses, domains or registration strings is permitted.

This relationship is not yet registered. The exact controlled context model is a blocking implementation detail for AC-07.

## 6. Party-to-capacity relationships

Party remains distinct from capacity entities. The following are proposed relationship types, not registered terms:

| Candidate relationship | Source | Target | Meaning |
|---|---|---|---|
| `dea:has-performer-capacity` | Party | Actor | The Party is asserted as a grounding or constituent of the Actor's performer capacity. |
| `dea:has-stakeholder-capacity` | Party | Stakeholder | The Party holds the Stakeholder participation capacity in the stated enterprise context. |
| `dea:has-ecosystem-participation-capacity` | Party | EcosystemActor | The Party holds the active ecosystem value-exchange capacity. |

Proposed common contract:

- Both endpoint cardinalities are `0..*`.
- Each assertion is temporal and provenance-required.
- The same Party may hold multiple capacities concurrently.
- A Party may ground multiple Actors; a composite Actor may be grounded in multiple Parties.
- An Actor may have no Party grounding, including system, AI-agent and hybrid Actors.
- Stakeholder and EcosystemActor remain different capacity types. Neither is a subtype or alias of the other or of Party.
- Unresolved identity is represented as unresolved; no Party is fabricated from a role label, archetype, account or external reference.
- Relationship provenance identifies the asserting source and evidence; temporal validity records when the capacity assertion holds, not merely when it was recorded.
- Withdrawal or supersession closes the assertion through the existing temporal lifecycle semantics; historical assertions are not overwritten.

The exact relationship identifiers, cardinality serialization and provenance payload MUST be checked against the canonical relationship ontology and runtime contract before registration.

## 7. DigitalIdentity subject contract

Keep `dea:DigitalIdentity` in the Data Profile. Its existing null artifact pointers are a known implementation gap.

**Proposed relationship:** `dea:represents-subject`, source `dea:DigitalIdentity`, target union `dea:Party | dea:Actor`.

Proposed contract:

- Exactly one subject per valid DigitalIdentity subject assertion.
- A Party subject may be Person, LegalOrganization or CollectiveBody.
- A non-party Actor subject remains valid, including system and AI-agent Actors.
- Stakeholder and EcosystemActor are not direct identity roots; resolve their identity subject through Party where known.
- One Party or Actor may have multiple DigitalIdentity records.
- A DigitalIdentity MUST NOT represent multiple subjects concurrently.
- Reassignment to a different subject MUST NOT silently reuse the same DigitalIdentity. End the prior subject assertion and create a new DigitalIdentity record for the new subject, preserving provenance and history.
- The subject relationship is temporal and provenance-required.
- Credentials, authenticators, accounts, tokens, access grants and authentication factors are not DigitalIdentity subjects and remain outside this CR.

The DigitalIdentity JSON Schema and generated artifacts must be implemented in the same tranche as the subject relationship. AC-09 remains open until the relationship-instance representation, subject-change rule, validation and artifact outputs are proven.

## 8. External identifier reconciliation

Reuse CR-011. Do not introduce a parallel identifier bridge.

- Canonical Party IDs are minted by OpenDEA and remain stable.
- ExternalIdentifier records remain source-scoped and correlated to Party through CR-011's reconciliation mechanism.
- Reconciliation retains authority, confidence, source, evidence, conflicts and resolution state.
- Existing inline `external_references` on Actor, Stakeholder and EcosystemActor remain backward compatible during transition.
- No field migration or bridge replacement occurs as a side effect of adding Party.
- Implementation MUST verify the current CR-011 runtime and registry contracts and reference existing ExternalIdentifier / EntityResolution structures rather than duplicate them.

## 9. Served-party and performer reference boundary

Do not overload `dea:serves` or stage-level Actor references.

The existing `dea:serves` relationship has a broad service/consumer/channel meaning and currently permits Actor, EcosystemActor, OrganizationalUnit, Stakeholder and ValueStream targets. The ten CR-VS-09 `customer_ref` mappings are application-level served-party references, not evidence that those six Actor archetypes are semantically valid served-party identity subjects.

**Proposed direction:** introduce a distinct Party-targeted relationship (candidate `dea:serves-party`) for an offering/process/service provider to identify a Party it serves. Retain `dea:serves` unchanged for its existing service/channel semantics unless the final relationship review demonstrates a safe, non-breaking extension.

The Value Streams catalogue must use a typed served-subject contract, not assume every served subject is a Party. The migration plan must distinguish:
- Party identity subjects (Person, LegalOrganization, CollectiveBody);
- non-Party market or segment classifications;
- organizational structures and channels;
- existing unresolved or insufficiently evidenced references.

No existing `customer_ref` is changed in this CR. No stage-level `actor_refs` is inferred from served-party mappings.

## 10. Normative artifact and conformance scope

On approval, the implementation tranche must update all authoritative and derived artefacts consistently:

1. `metamodel/dea-metamodel.yaml`: Party family, Identity Profile and approved relationships.
2. `metamodel/profiles/identity/profile.yaml`: profile declaration and entity membership.
3. `metamodel/profiles/ecosystem/profile.yaml`: dependency on Identity Profile for capacity relationships, if profile validation requires it.
4. `metamodel/profiles/data/profile.yaml`: dependency on Identity Profile for DigitalIdentity subject contract.
5. `metamodel/registry/entities.yaml` and `relationships.yaml`: regenerated canonical registries.
6. JSON Schemas for Party, Person, LegalOrganization, CollectiveBody and completed DigitalIdentity.
7. Relationship schema / vocabulary / runtime validation updates as required by the existing canonical model.
8. SQLite projection, Pydantic models, TypeScript interfaces, TTL, viewer graph and generated specification inventory.
9. Conformance tests for positive and negative cases, temporal/provenance constraints, profile dependencies, disjoint party forms, capacity optionality, and DigitalIdentity subject cardinality.
10. Versioning and release notes under the current semantic versioning policy.

No derived artefact is edited as an independent source of truth. All generated outputs must be reproducible from the normative source.

## 11. Required test cases

At minimum, tests MUST prove:

- Party is abstract and cannot be instantiated as a concrete record.
- Person, LegalOrganization and CollectiveBody conform to their Party specialization and are mutually disjoint.
- LegalOrganization does not inherit from or redefine Core Organization.
- Structural Organization may have zero or more evidenced legal-identity associations; the inverse cardinality is respected.
- Party can hold multiple capacities; one capacity may be associated with multiple Party subjects where composite representation is supported.
- System, AI-agent and hybrid Actors remain valid without Party links.
- Existing Actor-to-Role `dea:fulfills` behavior and CR-MET-025 cardinality/temporal/provenance rules are unchanged.
- Stakeholder and EcosystemActor remain distinct.
- DigitalIdentity has exactly one subject per valid assertion and may represent Party or non-party Actor.
- DigitalIdentity cannot directly use Stakeholder or EcosystemActor as its subject.
- Subject reassignment cannot overwrite historical identity binding.
- External identifiers do not replace canonical Party IDs and reuse CR-011 resolution.
- `dea:serves` remains unchanged; Party served-subject semantics use the approved separate relationship.
- Existing ten CR-VS-09 mappings and all six Actor records remain unchanged until separately approved consumer migration.
- No stage-level `actor_refs` are inferred from served-party mappings.

## 12. Coordinated implementation and migration gates

This CR cannot be implemented in isolation from its consumers.

Required approvals before normative merge:

- Metamodel architecture owner: this CR's detailed implementation contract.
- Actors catalogue owner: six-record disposition and Actor-capacity transition.
- Value Streams catalogue owner: typed served-subject contract and ten-mapping transition table.
- Stakeholders catalogue owner: Party grounding and capacity migration.
- Ecosystem Actors catalogue owner: Party grounding and capacity migration.
- Digital Identities catalogue owner: subject contract and record inventory.
- Information Models owners: nine-model impact disposition.
- Runtime/interoperability owner: CR-011 bridge and EntityResolution compatibility.

The companion migration plan defines the sequence, evidence requirements, compatibility window, qualification and rollback constraints. Its owner-approval fields must be completed before migration PRs are merged.

## 13. Acceptance criteria

- [x] AC-01 Accepted architecture D1-D9 from CR-MET-028 is the binding design authority.
- [x] AC-02 Core remains frozen; Identity Profile is the implementation location.
- [x] AC-03 Party and the three disjoint party forms' definitions and specialization rules approved (2026-12-26).
- [x] AC-04 LegalOrganization-to-Organization association direction and semantic distinctions approved (2026-12-26); controlled context vocabulary remains an implementation qualification item.
- [x] AC-05 Party-to-Actor, Party-to-Stakeholder and Party-to-EcosystemActor relationship contracts approved (2026-12-26); canonical serialization and identifiers remain subject to ontology/runtime verification.
- [x] AC-06 DigitalIdentity subject eligibility, cardinality, temporal and provenance rules approved (2026-12-26).
- [ ] AC-07 CR-011 identifier bridge and reconciliation compatibility verified.
- [x] AC-08 Separate Party served-subject relationship direction and non-Party served-subject treatment approved (2026-12-26); final relationship registration remains gated by canonical ontology review.
- [x] AC-09 Normative source, profile, registry, schema and generated-artifact scope baselined (2026-12-26).
- [ ] AC-10 Positive/negative conformance suite and runtime behavior baselined.
- [ ] AC-11 Actors, Value Streams, Stakeholders, Ecosystem Actors and Digital Identities owners approve their transition plans.
- [ ] AC-12 Nine Party-Relationship Information Model owners approve impact disposition.
- [ ] AC-13 Compatibility window, qualification, release and rollback plan approved.
- [x] AC-14 Implementation CR explicitly accepted on 2026-12-26; implementation remains gated by AC-07 and AC-10 through AC-13.

## 14. Explicit non-goals

- No Core entity, Core relationship or Core schema change.
- No automatic Actor-to-Party conversion or mandatory Actor grounding.
- No change to `dea:fulfills`, Role semantics or CR-MET-025.
- No merging of Stakeholder and EcosystemActor.
- No credential, account, authentication or authorization model.
- No new identifier scheme or duplicate ExternalIdentifier bridge.
- No silent `dea:serves` endpoint change.
- No change to the ten CR-VS-09 mappings, six Actor archetypes or stage-level performer references.
- No generic identity fields added to domain Information Models.
- No catalogue migration under this CR.

## 15. Acceptance and remaining gates

Sections 3-13 are accepted as the normative implementation baseline on 2026-12-26. The following remain mandatory before normative source changes or consumer migration:

- Verify CR-011 ExternalIdentifier / EntityResolution runtime and registry compatibility (AC-07).
- Implement and pass the positive/negative conformance suite and runtime behavior tests (AC-10).
- Obtain the affected catalogue, Information Model and runtime/interoperability owner approvals (AC-11 and AC-12).
- Approve compatibility window, qualification, release and rollback plan (AC-13).

The accepted baseline does not authorize automatic identity inference, record reclassification, catalogue migration, or changes to the existing six Actor records, ten CR-VS-09 mappings, or stage-level performer references. Normative implementation may proceed only through the gated, reviewable sequence after these dependencies are resolved.
