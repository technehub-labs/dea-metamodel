# CR-MET-023: Catalog Home Re-allocation — ISS / InfrastructureComponent / IntegrationInterface Pointers

| Field | Value |
|---|---|
| CR id | CR-MET-023 |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-metamodel (metamodel/dea-metamodel.yaml, metamodel/registry/entities.yaml) |
| Layer | Metamodel entity allocation |
| Depends on | CR-MET-022 (pointer-repoint precedent); dea-governance CR-022F (dual-home finding — owner resolution) |
| Lands against | main |

## Objective

Complete the CR-022F dual-home resolution by re-allocating three
`catalog_repo` pointers to the catalogues that physically hold the
records, per the owner's re-allocation decision (2026-12-05/06):

| Entity | Old pointer | New pointer |
|---|---|---|
| `dea:InformationSystemService` | `dea-catalog-platform-services` | `dea-catalog-information-system-services` (623 active records, CR-IS-CAT-03A..03E) |
| `dea:InfrastructureComponent` | `dea-catalog-application-components` | `dea-catalog-infrastructure-components` (kit bootstrap CR-IFC-CAT-01 landed this programme) |
| `dea:IntegrationInterface` | `dea-catalog-api-contracts` | `dea-catalog-integration-interfaces` (627 active records, CR-IS-CAT-04A/04B) |

## Rationale

The dual-home finding (CR-022F) observed that the three
IS-semantic-architecture repositories (information-system-services,
infrastructure-components, integration-interfaces) would duplicate
catalog homes for entities whose pointers resolved to platform-services /
application-components / api-contracts. The census proved the duplication
was a pointer problem, not a content problem: each repository holds its
own entity-typed records in its own id namespace (probe 2026-12-05:
zero cross-namespace overlap; ISS records are `dea:information-system-service-*`,
api-contracts records are `dea:api-*`, II records are
`dea:integration-interface-*` — complementary boundary views per the
CR-021 D-4 disposition, not copies). The owner directed re-allocation
(register-and-split) over archive.

Mechanics follow CR-MET-022 exactly: pointer edit + registry
regeneration (`generate_registry.py`, 164 entities / 121 relationships)
in the same change; no VERSION bump; governance register row updates
follow in dea-governance CR-023 (this CR merges first — the R1
ordering law).

## Acceptance criteria

1. The three `catalog_repo` values read as the new homes in
   `metamodel/dea-metamodel.yaml`.
2. `generate_registry.py` output committed (registry mirrors agree).
3. Metamodel CI green (this PR).
4. Reconciler R1/R4: every metamodel `catalog_repo` value appears as a
   register row with the entity in `entities[]` once dea-governance
   CR-023 lands (companion, ordered after this CR).

## NOT-List

- Does NOT change any other entity's pointer (ISC, ApplicationComponent,
  IntegrationComponent remain in application-components; API remains in
  api-contracts; PlatformService remains in platform-services).
- Does NOT migrate records between repositories (none needed — proven
  complementary, not duplicates).
- Does NOT touch the KNOWN_CATALOG_REPOS tuple + lock-step test (already
  named follow-up CR material by CR-MET-022; now also missing the new
  homes — the follow-up CR will bring it lock-step with the full
  catalog_repo fan-out).
- Does NOT bump the metamodel VERSION or any schema.
- Does NOT edit entity definitions or lifecycle fields (lifecycle
  scaffold→existing promotions are CR-MET-024, ordered after the
  population PRs of this programme land).
