# CR-MET-026: Party Identity Architecture and Participation Boundaries

| Field | Value |
|---|---|
| CR id | CR-MET-026 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Accepted (interim decisions D1-D7; implementation deferred) |
| Date | 2026-12-22 |
| Scope | Party identity semantics; Actor, Role, Person, Organization, Stakeholder, EcosystemActor and DigitalIdentity boundaries; cross-catalogue alignment |
| Related | ADR-002, ADR-003, ADR-013, CR-011, CR-MET-025, CR-ACT-08, CR-IM-CAT-04..06 |

## 1. Objective

Establish the semantic boundaries required before enriching the nine Party-Relationship Information Models. The current catalogues use Party, Actor, Stakeholder and EcosystemActor in overlapping ways, while Person is not a registered metamodel entity and the current Organization definition concerns organizational structure rather than legal-organization identity.

This CR records the evidence and proposes interim boundary decisions. It does not add or redefine a normative entity or relationship.

## 2. Problem statement

The current model distinguishes:
- Actor as an internal performer of enterprise work;
- Role as a responsibility-bearing definition fulfilled by Actor;
- Stakeholder as an external or affected party;
- EcosystemActor as an external party actively exchanging value;
- Organization as organizational structure, distinct from agency; and
- DigitalIdentity as a digital representation of a Stakeholder or Actor.

There is no canonical `dea:Party` or `dea:Person` entity. The Business Object catalogue's `object_class: party` is a domain classification, not a metamodel identity contract.

CR-ACT-08 admitted external Customer and Supplier archetypes as Actor records for served-party/value-stream references. This creates a boundary inconsistency with the current Actor schema and README, and with the EcosystemActor definition. The inconsistency needs a governed catalogue reconciliation, not an implicit interpretation.

## 3. Evidence and analysis

The detailed evidence, semantic comparison, CR-ACT-08 inconsistency, interim decisions and downstream guardrails are recorded in [Party Identity Architecture and Participation Boundaries](../docs/party-identity-architecture.md).

CR-MET-025 is the relevant relationship baseline: `dea:fulfills` is Actor → Role, inverse `dea:fulfilled-by`, temporal and provenance-required. Actor and Role are eligible measurement subjects. This CR preserves that contract and does not create Party-to-Role fulfilment.

## 4. Proposed interim decisions

- **D1 — Identity vs capacity:** distinguish the real-world party identity from the capacities in which it participates.
- **D2 — Actor boundary:** Actor remains a performer, not a synonym for Party. Human and organizational grounding does not collapse the identity and performer assertions; non-human Actors remain valid.
- **D3 — Role boundary:** preserve Actor → Role `dea:fulfills`; do not infer fulfilment from party type, employment, title or catalogue membership.
- **D4 — External participation:** preserve Stakeholder (external/affected perspective) and EcosystemActor (active external value exchange) as distinct from the identity subject.
- **D5 — Organization boundary:** retain the existing structural meaning of `dea:Organization`; do not silently redefine it as legal-organization identity.
- **D6 — Digital Identity:** retain DigitalIdentity as a digital representation, not the identity root. Defer its subject-link contract.
- **D7 — Domain models:** retain the nine Party-Relationship Business Objects as domain-specific information subjects; do not treat them as universal identity masters.

## 5. Decisions explicitly deferred

A subsequent implementation CR must decide:
1. Whether a canonical `dea:Party` identity entity is required and whether it belongs in Core or a profile.
2. Whether Person, legal Organization and collective bodies require separate types or classifications.
3. How legal-organization identity relates to structural `dea:Organization`.
4. The typed, temporal and provenance-bearing links between Party and Actor, Stakeholder and EcosystemActor.
5. DigitalIdentity subject eligibility and cardinality.
6. Canonical identifier and external-identifier reconciliation contracts.
7. Migration of CR-ACT-08 external party archetypes and dependent value-stream references.
8. The resulting shared and domain-specific Information Model boundaries.

The architecture owner accepted D1-D7 on 2026-12-25. This acceptance establishes the interim semantic baseline only; it does not authorize normative schema changes, identity-anchor implementation, or catalogue migration. AC-07 and AC-08 remain open and require their own approvals.

No new schema, relationship, registry entry, identifier scheme or catalogue migration is authorised by this CR.

## 6. Guardrails

Until the identity-anchor decision is implemented:
- Do not add generic party/person/organization identifier attributes to the nine models by assumption.
- Do not assert uniqueness or issuer semantics without an authoritative identifier scheme.
- Do not infer relationships from descriptions alone.
- Do not add `dea:structures` without a canonical Data Entity or Information Asset target.
- Do not change CR-MET-025 Actor–Role or measurement-subject semantics.
- Keep Party Credential as a separate technology-control boundary case.

## 7. Acceptance criteria

- [x] AC-01 Current metamodel and catalogue evidence reviewed.
- [x] AC-02 Actor, Role, Organization, Stakeholder, EcosystemActor and DigitalIdentity boundaries documented.
- [x] AC-03 CR-ACT-08 inconsistency identified with no silent record migration.
- [x] AC-04 CR-MET-025 semantics preserved.
- [x] AC-05 Nine Information Model enrichment guardrails documented.
- [x] AC-06 Interim decisions D1-D7 accepted by the architecture owner (2026-12-25).
- [ ] AC-07 Separate identity-anchor implementation CR approved before normative changes.
- [ ] AC-08 Cross-catalogue migration plan approved before dependent records are changed.

## 8. Non-goals

- No new Party or Person metamodel entity.
- No change to `dea:Organization`, Actor, Role, Stakeholder, EcosystemActor or DigitalIdentity schemas.
- No changes to canonical Actor, Role, Stakeholder, EcosystemActor or Business Object records.
- No Information Model artifact enrichment in this CR.
- No change to `dea:fulfills`, `dea:measures-subject` or the relationship registry.
