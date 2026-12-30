# CR-MET-036: Fail-Closed OpenDEAM Sync Reference Selection

| Field | Value |
|---|---|
| CR id | CR-MET-036 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Implemented (PR #258 merged at `37aded0452ae1bbf0052ca888d439c7b4735f549`) |
| Date | 2026-12-30 |
| Scope | Prevent manual OpenDEAM sync from silently falling back to a stale root-model tag |
| Related | dea-metamodel issue #223; dea-architecture-framework issue #38 |
| Change class | Workflow safety correction; no normative entity or relationship semantics |

## 1. Objective

Ensure the metamodel receiver checks out only an explicitly identified OpenDEAM model release. A missing or stale implicit fallback must never cause the viewer graph to be regenerated from an unintended historical root model.

## 2. Verified baseline

At review time:

- OpenDEAM root `VERSION` is `0.9.5`; published release `v0.9.5` is the current root-model release.
- Metamodel `metamodel/manifest.yaml` and `VERSION` both declare `1.0.0`.
- The current viewer graph correctly records `metamodel_version: 1.0.0` separately from `opendeam_model_pin: v0.9.5`.
- `.github/scripts/generate_entity_graph.py` reads the metamodel version from the manifest and derives the root-model pin from the checked-out model ref/version.
- The receiver workflow currently falls back to `v0.2.0` for manual dispatch when no input or dispatch payload is present. That fallback is stale and can regress the viewer graph.

## 3. Decision

The receiver must fail closed when no model ref is supplied:

1. Repository dispatch continues to use the explicit `client_payload.model_version` supplied by the root workflow.
2. Manual `workflow_dispatch` requires an explicit `model_ref`.
3. The workflow must not contain a hard-coded fallback tag.
4. If the resolved ref is empty, the workflow emits an actionable error and exits before checking out or generating artifacts.

The root model remains the source of its own version. The metamodel manifest remains the source of the metamodel version. Neither version is substituted for the other.

## 4. Implementation

- Remove the `v0.2.0` default and fallback from `.github/workflows/opendeam-sync.yml`.
- Require `model_ref` for manual dispatch.
- Retain the repository-dispatch `model_version` path.
- Add a conformance regression test that prevents reintroduction of an implicit stale fallback.
- Reconcile the informative README OpenDEAM pin with the current viewer graph source pin and enforce that parity in conformance.
- Do not change `metamodel/manifest.yaml`, `VERSION`, the viewer graph, or catalogue pointers in this tranche.

## 5. Dependency boundary

Root issue [dea-architecture-framework#38](https://github.com/technehub-labs/dea-architecture-framework/issues/38) owns canonical consumer registration, dispatch fan-out and source-run/per-consumer correlation. This CR only hardens the metamodel receiver's model-ref selection; it does not duplicate root-side projection or dispatch.

## 6. Acceptance criteria

1. Manual dispatch requires an explicit OpenDEAM ref.
2. Repository dispatch continues to resolve the supplied model version.
3. Empty ref input fails before checkout and generation.
4. No hard-coded historical fallback remains.
5. Conformance regression test and repository CI pass.
6. The metamodel and OpenDEAM version fields remain separate and sourced independently.
7. The README's human-readable OpenDEAM badge/link match `viewer/entity-graph.json.opendeam_model_pin`.

## 7. Non-goals

No catalogue pointer generation, remote catalogue writes, entity/relationship changes, metamodel version increment, OpenDEAM release creation or consumer fan-out implementation is included.
