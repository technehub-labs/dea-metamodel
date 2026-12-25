# CR-MET-028: Party Identity Anchor and Participation-Capacity Contract

| Field | Value |
|---|---|
| CR id | CR-MET-028 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Accepted (architecture decisions D1-D9; implementation and migration gates remain open) |
| Date | 2026-12-25 |
| Scope | Canonical party identity anchor; party forms; Actor, Stakeholder and EcosystemActor capacity links; DigitalIdentity subject contract; identifier reconciliation; consumer migration boundary |
| Depends on | Accepted CR-MET-026 (D1-D7; PR #233); implemented CR-MET-025; ADR-002; ADR-003; ADR-013; CR-011 |
| Companion proposals | CR-ACT-10; future Actors and Value Streams implementation CRs |
| Change class | Architecture and implementation contract proposal; no normative implementation in this CR |

## 1. Objective

Define the implementation contract that follows the accepted interim identity and participation boundaries in CR-MET-026. This CR evaluates a canonical Party identity anchor, the forms of party it can represent, its relationship to existing performer and external-participation concepts, DigitalIdentity subject semantics, and the consequences for identifiers and consuming catalogues.

The intent is to make identity reusable across business, ecosystem, information, governance and digital domains without turning Actor, Stakeholder, EcosystemActor, Role or DigitalIdentity into competing identity masters.

The architecture owner approved D1-D9 on 2026-12-25. This CR records the accepted architecture direction and implementation constraints. It does not itself add entities, relationships, schemas, profile declarations, registry entries, identifiers or catalogue migrations. Those changes remain gated by the outstanding implementation scope, consumer impact assessments and coordinated migration approvals.

## 2. Accepted architecture baseline

CR-MET-026 D1-D7 were accepted by the architecture owner on 2026-12-25 and recorded in PR #233.

The implementation MUST preserve these invariants:

1. Real-world party identity is distinct from participation capacity.
2. Actor denotes a performer, not a synonym for Party.
3. Role denotes responsibility; Actor fulfils Role through the implemented, temporal and provenance-required `dea:fulfills` relationship.
4. Stakeholder and EcosystemActor denote distinct external participation capacities, not identity roots.
5. Core `dea:Organization` retains its structural meaning and is not redefined as legal-organization identity.
6. DigitalIdentity remains a digital representation, not the identity subject.
7. Candidate, Citizen, Customer, Employee, Member, Partner, Patient, Subscriber and Supplier remain domain-specific Business Objects, not universal identity masters.

No design in this CR may weaken these invariants or change CR-MET-025.

## 3. Current metamodel evidence and constraints

### 3.1 Core and profile boundary

- ADR-002 freezes Core as a small, stable contract and requires new domain semantics to enter through profiles unless a new major Core version is approved.
- ADR-013 requires the Core to remain close to identity, semantics and state, while prohibiting Core accumulation for single-consumer or domain-specific needs.
- The current entity registry has `dea:Actor` in Core and `dea:Organization` as an abstract Core structural concept.
- `dea:Stakeholder` and `dea:EcosystemActor` are in the Ecosystem Profile.
- `dea:DigitalIdentity` is registered under the Data Profile, but its JSON Schema, SQLite table, Pydantic model and TypeScript interface pointers are currently null.
- There is no registered `dea:Party` or `dea:Person` entity.

### 3.2 Existing participation semantics

- Actor is an internal performer with forms human, team, system, AI-agent and hybrid.
- Stakeholder represents an external or affected-party perspective.
- EcosystemActor represents an external party actively exchanging value.
- Organization represents organizational structure, not legal identity.
- Role remains a responsibility-bearing definition fulfilled by Actor.
- The existing `dea:serves` relationship can target Actor, EcosystemActor, OrganizationalUnit, Stakeholder and ValueStream. Its current endpoint contract does not include a Party identity anchor.
- The current Actor, Stakeholder and EcosystemActor schemas carry loose `external_references` properties. CR-011 separately establishes governed external-identifier reconciliation and prohibits silently adopting source-system identifiers as canonical identity.

### 3.3 DigitalIdentity gap

The current DigitalIdentity definition describes a digital representation of a Stakeholder or Actor for authentication, authorisation and traceability. However, there is no generated schema or artifact contract, and no dedicated normative relationship that specifies its subject, subject cardinality, temporal validity or provenance.

The implementation must close this gap without treating a credential, account, login, token or authenticator as the real-world identity subject. Party Credential remains a separate technology-control boundary.

## 4. Accepted architecture decisions (D1-D9; 2026-12-25)

### D1 — Locate the Party identity anchor in a dedicated Identity Profile

**Accepted decision:** introduce a cross-cutting `dea:identity` profile depending on Core. Do not add Party or party-form entities to Core in this change.

Rationale:
- ADR-002's Core freeze makes a profile the compatible route for new identity-domain semantics without an unapproved Core expansion.
- A dedicated profile avoids making Party a sub-concept of the Ecosystem or Business Profile.
- Other profiles and catalogues may declare dependency on the Identity Profile when they need party identity semantics.
- A future proposal may reconsider Core placement only through the required major-version governance and evidence that the concept belongs in the universally mandatory Core contract.

The Identity Profile MUST NOT redefine Actor, Organization, Stakeholder, EcosystemActor, Role or DigitalIdentity.

### D2 — Establish Party as the abstract identity anchor

**Proposal:** define abstract `dea:Party` in the Identity Profile as the identity subject for a real-world person, legal organization or independently identifiable collective body.

Party identifies *who the subject is*. It does not assert:
- that the subject performs enterprise work;
- that the subject is a stakeholder in a particular process;
- that the subject actively exchanges value;
- that the subject fulfils a Role;
- that the subject owns or controls a digital credential; or
- that the subject is an organizational structure.

Party MUST have its own stable OpenDEA canonical identifier. Display names and source-system identifiers MUST NOT be identity keys.

### D3 — Represent materially different party forms explicitly

**Proposal:** provide the following Party specializations in the Identity Profile:

| Proposed type | Identity semantics | Boundary |
|---|---|---|
| `dea:Person` | A natural human person | Not an Actor assignment, employment relationship, Role or DigitalIdentity |
| `dea:LegalOrganization` | An organization recognized as a legal person or legal entity under an applicable jurisdiction | Not the existing structural `dea:Organization` |
| `dea:CollectiveBody` | An independently identifiable group or collective that is not necessarily a legal person | Not automatically a team Actor, OrganizationalUnit or legal organization |

The implementation CR MUST specify whether these forms are mutually exclusive, may overlap, or require a controlled party-form classification. It MUST NOT assume that every team, community, market segment, governance group or informal collection is a Party without an identity basis.

No jurisdiction-specific registration field or universal legal identifier is introduced without a separately governed identifier scheme.

### D4 — Preserve the existing Organization structural boundary

**Proposal:** retain `dea:Organization` as the existing abstract structural concept. Do not make `dea:LegalOrganization` a silent rename, alias or subtype of it.

The implementation CR MUST determine whether a typed relationship between LegalOrganization and Organization is required, and if so:
- whether one legal identity may correspond to multiple organizational structures;
- whether one organizational structure may span multiple legal identities;
- the temporal and provenance requirements; and
- whether the existing structural semantics support the relationship without redefining Organization.

No `dea:structures` relationship may be added without a canonical Data Entity or Information Asset target.

### D5 — Model participation capacities as linked assertions, not Party subtypes

**Proposal:** Party remains the identity anchor; Actor, Stakeholder and EcosystemActor remain distinct entities representing capacities or participation assertions.

The implementation CR SHOULD evaluate explicit, typed Party-to-capacity relationships. Candidate relationship labels for design review, not yet registered, are:

- Party has performer capacity → Actor;
- Party has stakeholder capacity → Stakeholder;
- Party has ecosystem participation capacity → EcosystemActor.

Each relationship must define:
- source and target endpoint types;
- cardinality in both directions;
- temporal validity;
- required provenance and assertion source;
- whether multiple concurrent capacities are valid;
- treatment of superseded or withdrawn capacity assertions; and
- how the same Party may hold more than one capacity without duplicate identity.

Actor grounding MUST remain optional where no Party identity exists. System, AI-agent and hybrid Actors MUST remain valid without being forced into Person, LegalOrganization or CollectiveBody. Where a composite Actor is grounded in multiple parties, the relationship must preserve that composition rather than invent a single identity.

Stakeholder and EcosystemActor records must not be silently equated with Party records or with each other.

### D6 — Define DigitalIdentity as a representation of one governed subject

**Proposal:** keep `dea:DigitalIdentity` in the Data Profile unless an explicit profile-boundary review demonstrates otherwise. Implement its missing schema and generated artifacts in a dependent implementation tranche.

The subject-link contract must distinguish:
- a Party identity subject (including Person, LegalOrganization or CollectiveBody);
- a non-party Actor subject (for example, a system or AI agent); and
- a Party capacity such as Stakeholder or EcosystemActor, which should normally resolve through the Party anchor rather than become a competing identity root.

The implementation CR MUST decide whether DigitalIdentity has exactly one subject per valid temporal assertion, whether subject changes require a new DigitalIdentity record or a new temporal assertion, and how multiple digital representations for one subject are handled.

A credential, authenticator, account, token or access grant is not itself a DigitalIdentity subject. Party Credential remains outside this identity-anchor change.

### D7 — Reuse governed external-identifier reconciliation

**Proposal:** use the canonical identity identifier as the OpenDEA identity and CR-011's governed reconciliation pattern for external identifiers.

Requirements:
- external identifiers remain source-scoped references;
- an external identifier MUST NOT replace the canonical Party ID by default;
- reconciliation outcomes, confidence, authority and conflicts remain explicit and auditable;
- no uniqueness, issuer, jurisdiction, namespace or resolution semantics are invented from a display name or an unqualified string;
- any transition from current inline `external_references` fields to a typed bridge must be separately scoped and compatibility-tested.

The implementation CR must verify the exact metamodel/runtime contract and whether an existing registered bridge entity is available before introducing any new entity.

### D8 — Correct served-party references without conflating them with stage performers

**Proposal:** Value Stream served-party references should ultimately resolve to Party identity or another explicitly typed served subject, not to Actor merely because Actor IDs currently satisfy the reference.

The implementation CR must audit whether `dea:serves` can be safely extended to Party under the profile-extension rules or whether a separate relationship is required. It must preserve:
- served-party identity references as distinct from stage-level `actor_refs`;
- the one-way embedded-reference model;
- the ten existing CR-VS-09 mappings until an approved transition is ready; and
- vendored Actor snapshot provenance and exact-set qualification during the compatibility period.

No Party IDs are to be fabricated from the six generic Actor archetypes. A mapping requires evidence of the actual identity subject.

### D9 — Keep domain Information Models domain-specific

The nine Party-Relationship Business Objects remain domain-specific subjects. Their models may reference a Party anchor only where the domain fact genuinely requires it and the reference contract is approved.

Do not add generic `partyId`, `personId` or `organizationId` fields by assumption. Do not copy identity, issuer, uniqueness or reconciliation semantics into each domain model.

## 5. Required consumer and catalogue impact assessment

The following impacts are mandatory before implementation approval:

| Consumer / domain | Required assessment |
|---|---|
| Actors catalogue | Record-by-record disposition of the six CR-ACT-08 archetypes; distinguish actual performer Actors from party identity and participation capacity; preserve IDs and lifecycle history through an approved transition |
| Value Streams catalogue | Replace the served-party target contract only after Party identity and reference validation are available; preserve all ten CR-VS-09 mappings until migration qualification |
| Stakeholders catalogue | Establish the Party subject of each stakeholder capacity without treating stakeholder type as identity |
| Ecosystem Actors catalogue | Establish the Party subject of each active external value-exchange capacity |
| Digital Identities catalogue | Implement the DigitalIdentity schema and subject-link contract; inventory existing records before migration |
| Party-Relationship Information Models | Identify common identity references versus domain-specific attributes; no premature universal ID fields |
| Identity reconciliation runtime | Align canonical Party identifiers with CR-011 resolution and ExternalIdentifier handling; preserve conflict and provenance records |

### 5.1 Existing served-party mapping disposition constraints

The ten current CR-VS-09 references must be retained as a compatibility set until the owning repositories approve and qualify a replacement contract.

The six archetype classes do not imply six Party records:

- Customer and Supplier may resolve to Person or LegalOrganization only when the actual subject is evidenced.
- Employee may resolve to Person only where the employee identity is actually represented; employee status is not itself a person-to-Actor identity assertion.
- Internal Asset Custodian may denote a responsibility, a person or a team. It must not be converted automatically to Party or Role.
- Market Segment is a market classification, not a Party identity by default.
- Governance Stakeholder may denote a person, legal organization or collective body, but the generic stakeholder label is not sufficient to create an identity record.

The final migration map must be record-specific, preserve source provenance, and explicitly identify any mapping that must move to a non-Party served-subject model.

## 6. Implementation boundary

After this CR is accepted, implementation MUST be split into independently reviewable and coordinated changes:

1. **Metamodel implementation:** add the approved Identity Profile, Party and party-form schemas, typed capacity relationships, DigitalIdentity subject contract, registry/specification/generated artifacts, and conformance tests.
2. **Actors catalogue transition:** implement only the approved Actor-side changes, with explicit record-level disposition and stable-ID continuity.
3. **Value Streams transition:** implement the approved served-party reference contract and consumer validator, then migrate mappings using the approved record-level transition table.
4. **Other catalogue transitions:** update Stakeholders, Ecosystem Actors and Digital Identities only under their respective repository governance.
5. **Information Model alignment:** update the nine Party-Relationship models only after the shared identity contract and domain-specific mapping are accepted.
6. **Cross-catalogue qualification:** prove semantic target validity, referential integrity, temporal/provenance conformance, offline snapshot integrity and rollback/compatibility behavior.

The metamodel and consumer changes MUST NOT be merged in an order that leaves a live consumer contract invalid or silently misclassified. Coordinated PRs may be prepared, but the merge order and compatibility window must be explicit.

## 7. Explicit non-goals

- No Party, Person, LegalOrganization or CollectiveBody entity is added by this proposal.
- No Core entity or relationship is changed.
- No existing Actor, Stakeholder, EcosystemActor, Organization, Role or DigitalIdentity record is migrated.
- No DigitalIdentity credential or authentication protocol is defined.
- No new identifier scheme, issuer authority or legal-entity registry is established.
- No served-party mapping or stage-level Actor reference is changed.
- No universal identity attributes are added to the nine Party-Relationship Information Models.
- No source-system identifier is adopted as an OpenDEA canonical ID.

## 8. Acceptance criteria

- [x] AC-01 CR-MET-026 D1-D7 accepted and recorded (PR #233).
- [x] AC-02 ADR-002, ADR-003 and ADR-013 constraints assessed.
- [x] AC-03 Existing Actor, Stakeholder, EcosystemActor, Organization and DigitalIdentity boundaries inventoried.
- [x] AC-04 DigitalIdentity's missing schema/artifact contract identified.
- [x] AC-05 Identity Profile versus Core placement approved (D1; 2026-12-25).
- [x] AC-06 Party anchor and proposed party forms approved at architecture level (D2-D3; detailed overlap/classification rules remain an implementation item).
- [ ] AC-07 Organization structural-to-legal-identity relationship decided.
- [x] AC-08 Typed Party-to-capacity link architecture approved (D5; endpoint, cardinality, temporal and provenance mechanics remain an implementation item).
- [ ] AC-09 DigitalIdentity subject eligibility, cardinality, temporal and provenance contract approved.
- [x] AC-10 CR-011-aligned external-identifier architecture approved (D7; exact runtime/bridge compatibility remains an implementation item).
- [ ] AC-11 Served-party reference contract and ten-mapping migration plan approved with Value Streams owner.
- [ ] AC-12 Actors, Stakeholders, Ecosystem Actors and Digital Identities catalogue transition plans approved.
- [ ] AC-13 Nine Information Model impact assessment approved.
- [ ] AC-14 Normative implementation scope, generated artifacts and conformance tests baselined before implementation.

## 9. Acceptance and remaining implementation gates

The architecture owner approved the D1-D9 direction on 2026-12-25. The accepted direction establishes the Identity Profile rather than Core expansion; the abstract Party anchor and proposed Person, LegalOrganization and CollectiveBody forms; the separation of Party identity from Actor, Stakeholder and EcosystemActor capacities; preservation of the structural Organization boundary; DigitalIdentity as a representation with a governed subject contract; CR-011-aligned external identifier reconciliation; served-party reference correction distinct from stage performers; and domain-specific Information Model boundaries.

This acceptance does not resolve detailed implementation choices explicitly reserved in this CR, including party-form overlap/classification, the exact LegalOrganization-to-Organization relationship, capacity-link cardinalities and temporal/provenance mechanics, DigitalIdentity subject cardinality and subject-change semantics, and the final Value Stream reference/migration contract. Those require the implementation baseline and affected-owner approvals.

No normative entity, relationship, schema, generated artifact, catalogue record, identifier or consumer reference is changed by this acceptance. AC-07, AC-09 and AC-11 through AC-14 remain open; AC-05, AC-06, AC-08 and AC-10 record accepted architecture direction, with detailed contracts still subject to implementation specification.
