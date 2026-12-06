# CR-MET-024: Entity Lifecycle Promotions — Canonicalisation Programme Census

| Field | Value |
|---|---|
| CR id | CR-MET-024 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-metamodel (metamodel/dea-metamodel.yaml, metamodel/registry/entities.yaml) |
| Depends on | CR-MET-023 (merged); the population/admission PRs of the canonicalisation programme (all merged 2026-12-06) |
| Related | CR-013 §5 (lifecycle backfill cites the register as observation source), CR-MET-017 (correction precedent: claims verified against fresh census) |

## Objective

Promote seven entity lifecycles `scaffold -> existing` on fresh,
repository-verifiable evidence — each catalogue now holds canonical
records (2026-12-06 census of merged origin/main state):

| Entity | Catalogue | Census evidence |
|---|---|---|
| dea:PhysicalResource | dea-catalog-physical-resources | 2,137 canonical (CR-PHR-CAT-03; UNSPSC v24 corpus) |
| dea:Skill | dea-catalog-skills | 742 canonical (CR-DEA-SKL-03) |
| dea:InformationSystemService | dea-catalog-information-system-services | 623 active (CR-IS-CAT-03B..03E; home registration CR-IS-CAT-03F) |
| dea:IntegrationInterface | dea-catalog-integration-interfaces | 627 active (CR-IS-CAT-04A/04B; registration CR-IS-CAT-04C) |
| dea:InformationSystemComponent | dea-catalog-application-components | 884 records (CR-IS-CAT-02C-P1..P6; bespoke index) |
| dea:ApplicationComponent | dea-catalog-application-components | 884 records (same census) |
| dea:IntegrationComponent | dea-catalog-application-components | 884 records (same census) |

Registry mirrors regenerated (164 entities / 121 relationships).

## Claims verified against the fresh census (CR-MET-017 precedent)

This CR intentionally does NOT promote the entities the census cannot
support. It also DEMOTES one entity the CI artifact-drift ratchet
correctly caught:

- `dea:InfrastructureComponent` stays `scaffold`: the
  infrastructure-components kit is bootstrapped (CR-IFC-CAT-01) but
  holds 0 records — the IFC-record migration (CR-IS-CAT-02-IFC) is the
  named promotion path.
- `dea:Blueprint`, `dea:Signal`, `dea:DigitalIdentity`,
  `dea:OrganizationalUnit` stay `scaffold`: zero canonical records
  (entity dossiers landed as the grounding scaffolds; population CRs
  are the promotion path).
- `dea:Tenet` remains `existing` (unchanged; the owner's rewrite branch
  remains the named population path).
- `dea:JourneyTouchpoint` was promoted in the first commit of this PR and
  is demoted back to `scaffold` here: the catalogue holds 142 canonical
  records, but the metamodel's artifact layer for the entity is entirely
  ungenerated (json_schema/sqlite/pydantic/ts all null — the
  CR-CATALOG-STRUCT-10 §2 derived-projection backfill), and the drift
  ratchet flagged exactly that gap (+1 stale). Per the ratchet's own
  rule the promotion is deferred until the artifact backfill lands;
  claiming `existing` without the generated artifacts would be the
  CR-MET-016 erroneous-observation class.

## Acceptance criteria

1. The eight `lifecycle:` values read `existing` in
   `metamodel/dea-metamodel.yaml`; registry mirrors agree.
2. Metamodel CI green.
3. Governance reconciler R1/R4 unaffected (allocations unchanged this
   CR; register v13 already landed, dea-governance CR-023).

## NOT-List

- Does NOT promote entities without records (see above — the CR is the
  correction-safe path).
- Does NOT change catalog_repo pointers, schemas, or definitions.
- Does NOT bump the metamodel VERSION.
