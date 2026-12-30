# CR-MET-033: Actor–Skill Possession and Assessment Separation

| Field | Value |
|---|---|
| CR id | CR-MET-033 |
| Owner | Emmanuel A. Otchere |
| Author | OpenDEA architecture programme |
| Reviewer | Emmanuel A. Otchere |
| Status | Implemented (PR #257 merged at `027f7e16b58fbeb8b2614b06ba2e0d6c1f8a9514`) |
| Date | 2026-12-30 |
| Scope | Canonical business-profile Actor → Skill possession; preserve the Agent → AgentSkill contract; bind proficiency evaluation to the existing Assessment profile without introducing a parallel assessment model |
| Related | dea-metamodel issue #251; CR-5; CR-MET-025; dea-catalog-actors; dea-catalog-skills; dea-catalog-roles |
| Change class | Additive relationship contract and assessment-use clarification; normative implementation and downstream migration remain gated on CR acceptance |

## 1. Objective

Resolve the mismatch between the business-profile definition of `dea:Skill` (a skill an individual Actor possesses or must develop) and the existing `dea:has-skill` relationship, whose endpoints are strictly `dea:Agent` → `dea:AgentSkill`.

The change must establish an explicit business-profile possession assertion without widening the agentic relationship, conflating Skill with AgentSkill, or inferring individual possession from Role assignment or Role requirements.

The CR also establishes how proficiency evaluation reuses the existing Assessment profile. It does not create a second assessment or credential model.

## 2. Verified baseline

The normative source currently establishes:

- `dea:Actor` as a business performer and `dea:Skill` as a business-profile entity allocated to `dea-catalog-skills`.
- `dea:has-skill` as Agent → AgentSkill, inverse `dea:skill-of`.
- `dea:fulfills` as Actor → Role (CR-MET-025).
- `dea:requires` as Role → Skill.
- The Assessment profile already provides `Assessment`, `AssessmentSubject`, `AssessmentCriterion`, `AssessmentResult`, `AssessmentFramework`, evidence references, confidence, assessor and temporal anchors (CR-5).

The current relationship endpoints therefore cannot represent Actor possession of a business Skill. Role fulfilment and Role requirements do not establish that the Actor possesses the required Skill.

## 3. Decision D1 — separate business possession relationship

Introduce the canonical relationship:

| Property | Normative decision |
|---|---|
| Canonical ID | `dea:possesses-skill` |
| Label | Possesses Skill |
| Category | structural |
| Category | realization |
| Direction | Actor → Skill |
| Generated inverse view | `dea:skill-possessed-by` (Skill → Actor) |
| Source endpoint | `dea:Actor` only |
| Target endpoint | `dea:Skill` only |
| Cardinality | source `0..*`; target `0..*` |
| Temporal | true |
| Provenance | required |
| Lifecycle | active |

The relationship asserts an Actor's possession of a Skill. It is not an assertion of a particular proficiency level, qualification, certification, or successful performance of a Task.

The relationship MUST NOT accept `Agent` or `AgentSkill` endpoints. The existing `dea:has-skill` relationship remains exactly Agent → AgentSkill, with inverse `dea:skill-of`; its endpoints and meaning MUST NOT be widened or reinterpreted.

## 4. Decision D2 — preserve the Role path without competency inference

The following relationships remain separate and unchanged:

- `dea:fulfills`: Actor → Role; records role assignment.
- `dea:requires`: Role → Skill; records a Role's required Skill.
- `dea:possesses-skill`: Actor → Skill; records an individual possession assertion.

No inference rule may derive `possesses-skill` from `fulfills` plus `requires`. A Role's requirements are not proof that every Actor assigned to that Role possesses those Skills. A missing possession assertion is unknown, not evidence of absence or deficiency.

## 5. Decision D3 — proficiency assessment reuses CR-5

Proficiency is an evaluated result, not an intrinsic attribute of the Actor or Skill and not an unqualified property of the possession relationship.

Use the existing Assessment profile:

1. An `AssessmentSubject` references the Actor through `entity_ref`.
2. An `Assessment` identifies the applicable `AssessmentFramework`, scope and assessment event.
3. An `AssessmentCriterion` identifies the specific competency being evaluated through the existing `dea:assesses` relationship to the canonical `dea:Skill`.
4. An `AssessmentResult` references the subject through `subject_ref` and the criterion through `criterion_ref`, and records the score or other framework-defined result, confidence, assessor, evidence references, provenance and temporal anchors.
5. The canonical `dea:assesses` relationship links the `AssessmentResult` to the `AssessmentSubject` (or directly to the Actor only where the CR-5 scope and identity rules permit that representation).

The assessment criterion and framework define what proficiency means, how it is evaluated, and how scores or ordinal levels are interpreted. Results from different frameworks or criteria MUST NOT be treated as directly comparable without an explicit mapping.

The AssessmentSubject wrapper is retained where explicit assessment scope is material. It is not a new Actor identity and does not replace the Actor entity. The typed AssessmentCriterion → Skill `assesses` edge makes the skill-specific competency explicit without introducing free-text-only targeting or a duplicate SkillAssessment entity.

## 6. Decision D4 — qualification and certification are not implied

CR-MET-033 does not introduce a Qualification, Credential or Certification entity. AssessmentResult records an evaluation; it does not by itself establish that an external awarding body issued a credential or that a regulated qualification is held.

If a later use case requires credential issuance, issuer authority, award criteria, credential identity, validity, revocation or verification, that requires a separately scoped CR with evidence and trust-boundary analysis. A possession relationship or proficiency score MUST NOT be used as a substitute.

## 7. Evidence, time and lifecycle

- `possesses-skill` is a temporal assertion with required provenance. Its evidence and provenance must identify the basis and source of the assertion.
- Relationship validity describes when the possession assertion applies; it does not encode the date of an assessment or the validity period of a credential.
- Assessment evidence time, assessment time and result applicability remain distinct under CR-5 and CR-6.
- Assessment results are immutable historical evaluation records under their existing lifecycle and correction rules; a later result does not rewrite an earlier result.
- Skill development plans or intentions MUST NOT be represented as current possession. A development need or target is not proof of present competence.

## 8. Implementation and generated-artifact scope

Implemented by [PR #257](https://github.com/technehub-labs/dea-metamodel/pull/257), merged at `027f7e16b58fbeb8b2614b06ba2e0d6c1f8a9514`. The normative source, relationship registry, relationship-instance schema, ontology, SQLite relationship constraint, TypeScript vocabulary, relationship catalogue specification and conformance tests are aligned in this tranche. The runtime service also rejects cross-profile endpoint substitutions and enforces the required structured provenance for this relationship.

Following CR acceptance, implementation must update the normative source first and regenerate all derived representations from it, including as applicable:

- relationship registry and relationship-instance schema enum;
- ontology/RDF relationship declarations and inverse view;
- SQLite relationship constraints and projections;
- Pydantic and TypeScript relationship vocabularies;
- viewer and documentation projections;
- relationship crosswalk and migration guidance;
- conformance fixtures and validators.

Positive fixtures must establish Actor → Skill via `possesses-skill` with complete provenance and Agent → AgentSkill via `has-skill`. Negative fixtures must reject missing possession provenance, Actor → AgentSkill, Agent → Skill, Skill → Actor in the canonical direction, and any attempt to use `has-skill` for business-profile Actor possession. Tests must also preserve Actor → Role `fulfills` and Role → Skill `requires` unchanged and prove that their composition does not infer possession.

The implementation must inspect all generated outputs and repository generators before editing derived files. Generated files must not be hand-maintained where a deterministic generator exists.

## 9. Downstream coordination

| Consumer | Required boundary |
|---|---|
| `dea-catalog-actors` | May adopt Actor → Skill possession only after the normative relationship is implemented and released; free-text capability descriptions are not relationship instances or possession evidence. |
| `dea-catalog-skills` | Remains the canonical owner of Skill identities; AgentSkill identifiers are not substitutes for Skill identifiers. |
| `dea-catalog-roles` | Retains Role → Skill `requires`; no implied Actor possession or change to Role requirement semantics. |

No catalogue backfill, bulk conversion, or admission of Actor possession records is authorized by this proposal. Each consumer must record its owner disposition and migration approach before adoption.

## 10. Acceptance criteria

1. Actor → Skill possession is represented by a distinct, typed canonical relationship.
2. Agent → AgentSkill `has-skill` endpoints and semantics remain unchanged.
3. Actor → Role `fulfills` and Role → Skill `requires` remain unchanged, with no inferred possession.
4. AssessmentResult and AssessmentSubject are reused for proficiency evaluation; no duplicate assessment construct is introduced.
5. Proficiency, possession, development intent, qualification and certification remain distinct.
6. Required provenance, temporal semantics and evidence boundaries are represented consistently.
7. Normative source, generated registries, schemas, RDF, SQLite, language projections and documentation agree after implementation.
8. Positive, negative and regression conformance tests pass.
9. Actor, Skills and Roles catalogue owners have recorded downstream dispositions before catalogue adoption.
10. Repository CI passes on the exact implementation commit, and the issue/PR/CR retain traceable evidence.

## 11. Non-goals

- Does not widen or redefine `dea:has-skill`.
- Does not equate `dea:Skill` with `dea:AgentSkill` or `dea:Capability`.
- Does not infer possession from Role fulfilment, Role requirements, free-text Actor descriptions or Task performance.
- Does not define a universal proficiency scale or compare scores across assessment frameworks.
- Does not introduce credential issuance, qualification, certification or awarding-body semantics.
- Does not authorize downstream catalogue migration or record backfill.
