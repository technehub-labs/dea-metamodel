# CR-MET-032: Canonical Identifier Taxonomy, Namespace and Instance Identity

| Field | Value |
|---|---|
| CR id | CR-MET-032 |
| **Owner** | Emmanuel A. Otchere |
| **Author** | OpenDEA architecture programme |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-30 |
| Scope | Reconcile canonical semantic identifiers, entity-instance identifiers and relationship-instance identifiers; establish the normative identity contract before allocator implementation |
| Depends on | CR-001; CR-002; CR-003; CR-008; CR-9D; ADR-003; CR-MET-031; CR-EA-CAT-16 in dea-catalog-ecosystem-actors |
| Change class | Identity architecture and conformance policy; no identifier migration or allocator implementation authorized |

## 1. Objective

Establish one internally consistent, machine-verifiable identity contract for OpenDEA. The current repository contains conflicting statements about identifier syntax and does not fully define the identity or allocation of entity and relationship instances.

This CR is an architecture and policy proposal. It must be accepted before implementation. It does not select or deploy an allocator, change existing IDs, migrate catalogue records, or authorize downstream consumers to invent local ID rules.

## 2. Verified problem statement

The current repository has several distinct but insufficiently separated identity layers:

1. **Metamodel definition identity:** IDs for entity types, relationship types, profiles and vocabulary concepts, held in the normative metamodel and generated registries. Examples include `dea:BusinessCapability` and `dea:realizes`.
2. **Entity-instance identity:** the `id` of an actual model/catalogue entity conforming to an entity schema. Existing examples include `dea:ecosystem-actor-acme-bank`.
3. **Relationship-instance identity:** the identity of an instantiated assertion connecting source and target entities. The relationship-instance schema currently leaves `id` optional and only constrains it to a string when present.
4. **External identity:** identifiers issued by external systems and represented through `external_references` or CR-MET-031's ExternalIdentifier contract. These are not OpenDEA canonical IDs.

The present specifications do not consistently distinguish these layers:

- `docs/adr/ADR-003-canonical-identity.md` requires lowercase dot-namespaced identifiers for every entity, relationship, assertion, evidence item and rule, citing examples such as `opendea.entity.capability`.
- `docs/semantics.md` describes metamodel definition IDs as `dea:` plus PascalCase for entity types and kebab-case for relationship types.
- `specification/naming-conventions.md` describes concept IDs as `dea:` plus PascalCase, but its instance-ID row says `prefix:type-slug` and gives dotted examples (`cap.customer-service`, `agent.customer-service`).
- `schemas/entities/entity.json` and `schemas/entities/ecosystem-actor.json` constrain instance `id` to `^[a-z][a-z0-9-]*:[a-z0-9-]+$`, a single-colon, lowercase CURIE-like form.
- `schemas/relationships/relationship-instance.json` applies that pattern to `source_id` and `target_id`, but its own optional `id` has no pattern, uniqueness scope or generation rule.
- The manifest declares a namespace URI and `dea` prefix, while the naming guide also describes nested profile prefixes such as `dea:<profile>:`; these cannot satisfy the current one-colon instance-ID pattern.
- The schema describes its ID as “URN-style”, but the manifest's namespace URI and the schema's CURIE-like lexical form do not by themselves establish a complete URI/URN resolution contract.

These are normative-source conflicts, not merely editorial inconsistencies. A consumer cannot safely derive an allocator or validate every identity layer from the current documents.

## 3. Binding distinctions to preserve

The target contract must keep the following distinctions explicit:

- A metamodel definition ID identifies a semantic type or vocabulary concept; it is not an entity-instance ID.
- An entity-instance ID identifies one canonical model entity; it is not a display name, filename, catalogue key, external identifier or upstream entity-allocation key.
- A relationship type ID identifies a relationship semantic; a relationship-instance ID identifies one assertion of that relationship.
- `dea:entity-ecosystem-actor` in OpenDEAM identifies the allocated metamodel entity type. It must never be used as an EcosystemActor record ID.
- ExternalIdentifier values remain scoped to their issuing ExternalSystem and scheme. They must never be adopted as canonical IDs.
- File paths, slugs, aliases, labels and display names are projections or lookup affordances, not independent identity authorities.

## 4. Decisions requested

### D1. Identity taxonomy

Ratify the four-layer identity taxonomy in §2 and require every normative specification, schema, runtime and catalogue contract to name the applicable layer explicitly.

### D2. Canonical syntax and namespace

Choose one canonical lexical grammar for each identifier layer and define:

- whether the identifier is a CURIE, URI, URN or another explicitly named token form;
- the namespace/prefix registry and its authoritative owner;
- permitted local-part character set, case, separators and segment structure;
- whether profile namespaces are represented by registered prefixes or encoded within a single namespace local part;
- resolution behavior, if any, and the distinction between syntactic validity and resolvability.

The accepted grammar must be implementable by JSON Schema and all generated validators without contradictory examples.

### D3. Definition-ID compatibility

Confirm the canonical identity treatment of existing metamodel definition IDs, including the current `dea:PascalCase` entity identifiers and `dea:kebab-case` relationship identifiers. No definition ID is to be rewritten merely to make it resemble an instance ID.

If ADR-003 is retained, amended or superseded, the decision must explicitly identify which parts apply to definition IDs, entity instances and relationship instances. The current blanket wording must not remain in conflict with the actual normative registry.

### D4. Entity-instance allocation authority

Choose the governing allocation model and authority for new entity-instance IDs. The decision must evaluate, at minimum:

- centrally assigned opaque tokens;
- deterministic, type-qualified human-readable tokens;
- UUID/ULID or another standardized token family;
- any other explicitly justified scheme.

The selected model must define global or namespace-scoped uniqueness, collision detection, concurrency behavior, retry semantics, reproducibility, and the authoritative allocation record. It must not derive identity from a mutable display name or silently adopt an external identifier.

No allocator or local fallback is authorized until this decision is accepted and its contract is specified.

### D5. Relationship-instance identity

Decide whether relationship-instance IDs are mandatory for all persisted assertions and define their namespace, uniqueness scope and allocation authority.

The contract must distinguish:
- relationship type identity;
- assertion identity;
- source/target endpoint references;
- repeated assertions over different effective intervals;
- independently evidenced or provenance-distinct assertions.

A source/target/type triple alone must not be assumed to identify one assertion where temporal, provenance or lifecycle distinctions permit multiple assertions.

### D6. Immutability and identity change

Ratify the lifecycle rules for identity:

- IDs are immutable after canonical admission/publication.
- A display-name or label change does not change identity.
- A semantic replacement receives a new identity and an explicit supersession/continuity assertion.
- Retirement does not release an ID for reuse.
- Merge, split, successor/predecessor and correction of mistaken identity require attributable decisions, preserved history and explicit lineage.
- A changed namespace or grammar does not silently rewrite existing identifiers.

The accepted contract must distinguish correction of an erroneous assertion from replacement of the entity itself.

### D7. Legacy compatibility and migration

Define the compatibility treatment for all currently published identifiers and schema examples. Preserve existing canonical IDs by default.

Any migration must be separately scoped and must include:
- a complete old-to-new mapping, if IDs actually require replacement;
- consumer and catalogue owner impact assessment;
- alias/resolution behavior and deprecation windows;
- referential-integrity validation across entity and relationship instances;
- rollback and immutable audit evidence.

No broad ID rewrite is implied by this CR.

### D8. Conformance and implementation boundary

Require positive and negative tests for each identity layer, namespace registration, invalid separators/case, duplicate IDs, collision handling, relationship-instance identity, immutability, external-reference isolation and legacy compatibility.

All schemas, Pydantic models, TypeScript interfaces, SQLite projections, RDF/TTL serializations, registries, runtime APIs, examples and documentation must be generated from or validated against the accepted normative contract. Derived artifacts must not independently redefine identity semantics.

## 5. Recommended architecture direction for owner consideration

The following is a recommendation for deliberation, not an approved decision:

1. Retain the existing registry-controlled semantic IDs for metamodel definitions; do not conflate these with catalogue record IDs.
2. Treat entity-instance and relationship-instance identifiers as separate identity classes with explicit allocation contracts.
3. Retain the existing canonical `dea` namespace only if its owner, prefix mapping and resolution semantics are made explicit and the profile-prefix conflict is resolved.
4. Prefer an allocation mechanism that is independent of mutable labels and external identifiers, with a durable authoritative uniqueness registry. A readable type discriminator may be retained as a non-identity prefix, but the stable token must not depend on the entity's display name.
5. Preserve already published IDs. Do not perform a mass migration merely to regularize syntax.
6. Make relationship assertion identity explicit where assertions carry independent temporal, provenance or lifecycle histories.

The precise token family, grammar, namespace structure, allocator service and relationship ID requirement remain open decisions for owner ratification.

## 6. Required evidence and analysis before implementation

The implementation CR must include:

- a complete inventory of normative definition IDs, existing entity-instance IDs and relationship-instance IDs across the metamodel and representative catalogues;
- an impact matrix for ADR-003, `docs/semantics.md`, `specification/naming-conventions.md`, the manifest, all entity schemas and the relationship-instance schema;
- an audit of runtime identity generation, equality, lookup, persistence and serialization behavior;
- an assessment of existing catalogue allocation authorities and cross-catalogue referential-integrity gates;
- a documented decision on whether definition IDs and instance IDs use one namespace or distinct registered namespaces;
- version impact and a migration/no-migration disposition.

The EcosystemActor catalogue's CR-EA-CAT-16 is a concrete consumer finding: its pinned metamodel schema provides a lexical pattern but no generation, namespace-allocation or collision-resolution contract. This CR resolves the upstream policy gap before that catalogue or any other consumer implements a local allocator.

## 7. Explicit exclusions

This CR does not:

- change any current normative definition ID or existing entity-instance ID;
- introduce or implement an allocator, ID service, hash, slug, sequence, UUID or ULID policy;
- require relationship-instance IDs before the D5 decision is ratified;
- migrate catalogue records or rewrite references;
- adopt external identifiers as canonical IDs;
- change Party, Actor, Stakeholder, EcosystemActor or DigitalIdentity identity semantics beyond the shared identifier contract;
- authorize any catalogue admission, research scope, Party conversion or production write path.

## 8. Acceptance criteria

- [ ] D1-D8 are explicitly dispositioned by the accountable metamodel owner.
- [ ] ADR-003, `docs/semantics.md` and `specification/naming-conventions.md` are reconciled with the normative registry.
- [ ] Definition IDs, entity-instance IDs, relationship-instance IDs and external identifiers are formally distinguished.
- [ ] Canonical syntax, namespace ownership and resolution semantics are explicit for each applicable layer.
- [ ] Entity-instance allocation authority, uniqueness scope and collision/concurrency behavior are defined.
- [ ] Relationship-instance identity and uniqueness requirements are explicit.
- [ ] Immutability, retirement, replacement, merge/split and legacy compatibility rules are explicit.
- [ ] A complete implementation and consumer-impact plan is approved before derived artifacts or runtime behavior change.
- [ ] No existing ID, catalogue record, relationship, candidate or external reference is modified by this proposal.

## 9. Implementation boundary

Proposed architecture and policy only. Owner disposition is required before implementation. The follow-on implementation CR must be independently reviewable and must not bundle catalogue migration or entity admission.
