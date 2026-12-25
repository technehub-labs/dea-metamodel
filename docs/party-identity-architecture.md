# Party Identity Architecture and Participation Boundaries

**Status:** Accepted interim architecture baseline (D1-D7; 2026-12-25)  
**Authority:** OpenDEA metamodel  
**Related:** ADR-002, ADR-003, ADR-013, CR-011, CR-MET-025, CR-ACT-08, CR-IM-CAT-04 through CR-IM-CAT-06

## 1. Purpose

This assessment establishes the semantic boundaries needed before enriching the Party-Relationship Information Models. It distinguishes the identity of a real-world party from the capacities in which that party participates, the performers that execute enterprise work, the responsibilities fulfilled by performers, and the digital representations used by systems.

The architecture owner accepted the interim decisions D1-D7 on 2026-12-25. This document establishes the accepted semantic baseline; it does not add an entity, relationship, schema field, vocabulary term, catalogue record, or migration. Those changes require a subsequent approved implementation CR.

## 2. Evidence baseline

The current metamodel and catalogues establish the following:

1. The Core entity registry contains `dea:Actor` and `dea:Organization`, but no `dea:Party` or `dea:Person`.
2. The current `dea:Organization` definition is structural: it represents organizational structure and is explicitly distinct from Actor agency. An Organization may act as an Actor, but the two assertions are not identical.
3. `dea:Actor` is a performer of enterprise processes. Its schema describes internal performers and distinguishes human, team, system, AI-agent and hybrid performer forms.
4. `dea:Role` is a responsibility-bearing definition. CR-MET-025 establishes `dea:fulfills` from Actor to Role, with inverse `dea:fulfilled-by`; the relationship is temporal and provenance-required. It preserves the upstream multiplicity. Actor and Role are also eligible measurement subjects.
5. `dea:Stakeholder` is an external or affected party whose relationship with the enterprise is engaged in or affected by enterprise processes.
6. `dea:EcosystemActor` is an external party that actively exchanges value with the enterprise. Its defining criterion is active value exchange, not internal work performance.
7. `dea:DigitalIdentity` is described as a digital representation of a Stakeholder or Actor for authentication, authorisation and traceability. It is not the real-world subject's identity.
8. ADR-003 requires stable canonical identifiers and prohibits using display names as identity. CR-011 distinguishes canonical identity from external identifiers and prohibits silently adopting source-system identifiers.
9. The Business Object catalogue uses `object_class: party` as a domain classification. This does not, by itself, establish a metamodel entity `dea:Party`.
10. The nine Party-Relationship Information Models represent distinct Business Objects: Candidate, Citizen, Customer, Employee, Member, Partner, Patient, Subscriber and Supplier. They are not a single universal identity model. Party Credential remains a separately classified technology-control boundary case.

## 3. Semantic boundaries

| Concept | What it identifies | What it does not identify |
|---|---|---|
| Party (conceptual term) | A real-world person, organization or collective that can be the subject of business identity and relationships | A performer, responsibility, access credential or domain-specific relationship |
| Person | A natural human being as an identity subject | An Actor assignment, Role, employment relationship or Digital Identity |
| Organization | In the current metamodel, an organizational structure; it may act as an Actor | A legal-entity identity merely by virtue of the current `dea:Organization` definition |
| Actor | A performer that carries out enterprise work | The underlying person or organization identity, a Role, or authority to act |
| Role | A responsibility-bearing definition and its required Skills | The incumbent performer or the party's identity |
| Stakeholder | An external or affected-party perspective in relation to enterprise activity | A universal identity anchor or internal performer |
| EcosystemActor | An external party in an active value-exchange capacity | A universal identity anchor or an internal Actor |
| DigitalIdentity | A digital representation used for authentication, authorisation and traceability | The real-world party, Actor or Stakeholder itself |
| ExternalIdentifier | A source-specific identifier linked to a canonical entity through governed reconciliation | An OpenDEA canonical identifier |

The term *Party* is useful as an identity-domain concept, but the current metamodel does not define it as a canonical entity. That absence must not be concealed by treating Actor, Stakeholder, EcosystemActor or a Business Object party subclass as an implicit substitute.

## 4. Critical cross-catalogue inconsistency

CR-ACT-08 admitted Customer, Supplier and other party archetypes into the Actors catalogue to satisfy served-party and value-stream references. Its rationale distinguishes participation in a value stream from merely being affected by it.

However, the current Actor schema and catalogue README define Actor as an internal performer, while the Ecosystem Profile already defines EcosystemActor for external parties that actively exchange value. The admitted Customer and Supplier Actor records are therefore not cleanly aligned with the current normative Actor boundary. Their `scope: ecosystem` and descriptive participation claims do not, by themselves, establish that they are internal performers or create a canonical Actor-to-process execution assertion.

This is a real catalogue/metamodel alignment issue. It must be resolved through a dedicated Actors catalogue CR and any necessary value-stream or ecosystem-catalogue coordination. This assessment does not reclassify or migrate those records.

## 5. Accepted interim architecture decisions (D1-D7)

### D1. Separate identity from participation capacity

Treat the identity of a real-world party as distinct from the capacities in which it participates. A party may have multiple enterprise relationship capacities over time. A capacity assertion must not be mistaken for a new identity merely because it is represented by a different catalogue entity today.

### D2. Do not equate Party with Actor

Actor remains the performer concept. A human Actor may be grounded in a natural person, and an organizational Actor may be grounded in an organization, but the identity subject and the performer assertion are different semantic claims. Team, system, AI-agent and hybrid Actors must remain representable without forcing them into a natural-person or legal-organization identity.

### D3. Preserve Role as responsibility, not identity

CR-MET-025 remains authoritative: Actor fulfils Role through `dea:fulfills`. Do not introduce Party-to-Role fulfilment or infer an Actor's Role from employment, party type, job title or catalogue membership. A Role assignment does not prove Skill possession or process execution.

### D4. Preserve Stakeholder and EcosystemActor distinctions

Stakeholder denotes an external or affected relationship perspective. EcosystemActor denotes active external value exchange. Neither is synonymous with Party identity. The same real-world party may be represented in more than one capacity, but the current model has no canonical identity-link contract that should be guessed or fabricated.

### D5. Preserve the Organization boundary

Do not make the current `dea:Organization` a synonym for legal organization identity or silently redefine it as a Party specialization. Its current definition is organizational structure. If a legal-organization identity type is required, its semantics and relationship to organizational structure must be decided explicitly.

### D6. Keep DigitalIdentity as representation

DigitalIdentity is not the identity root. It represents a subject for digital authentication, authorisation and traceability. Its subject-link contract, cardinality, temporal semantics and support for non-human/system identities require explicit treatment before adding a generic Party link.

### D7. Keep domain Party Business Objects distinct

Candidate, Citizen, Customer, Employee, Member, Partner, Patient, Subscriber and Supplier remain domain-specific Business Objects. Their Information Models should express the information required by each declared domain purpose. They must not independently invent universal party identifiers, person/organization structures or identity-reconciliation rules.

## 6. Target architecture questions requiring a separate implementation decision

The evidence supports separating identity from capacity, but does not yet justify silently selecting a new metamodel entity shape. The following decisions require a dedicated implementation CR with impact analysis:

1. **Identity anchor:** whether OpenDEA needs a canonical `dea:Party` entity, and whether it belongs in Core or a profile.
2. **Party forms:** whether natural Person, legal Organization and collective bodies require distinct entity types, controlled classifications, or another representation.
3. **Organization reconciliation:** how a legal-organization identity relates to the existing structural `dea:Organization` without collapsing identity and structure.
4. **Capacity links:** how Party identity relates to Actor, Stakeholder and EcosystemActor, including cardinality, temporal validity and provenance.
5. **Digital identity subjects:** whether DigitalIdentity should link to Party, Actor, Stakeholder, or a constrained combination, and how multiple identities and credentials are represented.
6. **External identifiers:** how source-specific identifiers are reconciled to the selected identity anchor while preserving ADR-003 and CR-011.
7. **Catalogue reconciliation:** how CR-ACT-08's external party archetypes are aligned without losing value-stream references or asserting unsupported execution.
8. **Information Model consequences:** which common identity semantics belong in a shared model, which remain domain-specific, and how the nine existing models should reference the resulting architecture.

## 7. Guardrails for the Information Model enrichment tranche

Until the identity-anchor implementation decision is approved:

- Do not add a universal `partyId`, `personId` or `organizationId` attribute to the nine models by assumption.
- Do not claim system-wide uniqueness, issuer authority, namespace, persistence, reuse or resolution semantics without evidence and a governed identifier scheme.
- Do not duplicate ECF or other catalogue metadata as domain attributes.
- Do not treat `lifecycleState: active` as a complete business lifecycle.
- Do not infer typed relationships from adjacent Business Object descriptions alone.
- Do not add `dea:structures` merely because a model is a Party Information Model; that relationship requires a canonical Data Entity or Information Asset target and an explicit modelling basis.
- Keep Party Credential outside the Party profile pending its separate technology-control review.
- Retain evidence, provenance, temporal validity and explicit identity reconciliation for every identity assertion.

## 8. Approved sequence and remaining gates

1. **Complete:** D1-D7 accepted as the interim semantic baseline (2026-12-25).
2. Prepare and approve the identity-anchor implementation CR, including Core-versus-Profile analysis, identity forms, typed temporal/provenance-bearing capacity links, DigitalIdentity subject contract, identifier reconciliation and catalogue impacts.
3. Prepare the coordinated Actors, Value Streams and other affected catalogue transition plan, including explicit preservation and disposition of the ten existing served-party mappings.
4. Implement the canonical identity and reference contracts only after the implementation CR and migration plan are approved.
5. Execute coordinated catalogue changes and cross-catalogue qualification; preserve resolvability and provenance throughout the transition.
6. Reassess and enrich the nine Party-Relationship Information Models against the approved canonical contracts.

## 9. Change boundary

Acceptance changes the governance status of D1-D7 only. It does not alter the normative entity registry, relationship registry, schemas, generated artifacts, catalogue records, identity mappings, or any of the nine Information Model artifacts.
