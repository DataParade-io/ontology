# schema/

LinkML modules for the DataParade public ontology. Author here. Optional OWL/JSON Schema views belong in `../generated/`.

| File | Contents |
|------|----------|
| `ontology.yaml` | Root schema (imports the modules below) |
| `core.yaml` | `NamedThing`, `Fact`, `FactSource`, `Finding`, `Evidenced`, `Association`, shared slots |
| `static.yaml` | `System`, `Actor`, `ExternalSystem`, `Container`, `Component`, and `DataHandlingAsset` (mixin with the privacy properties of an asset) |
| `portfolio.yaml` | `Scope`, `inPortfolio` |
| `deployment.yaml` | `Environment`, `DeploymentNode`, `InfrastructureNode`, `Instance` |
| `boundary.yaml` | `Boundary` node, `Inside` edge (`inside`, with `confidence` and `evidence`), `BoundaryKind`; region boundaries carry `countryCode`, `cloudRegion`, `jurisdiction` |
| `privacy.yaml` | `SendsDataTo` / `sendsDataTo`, and `dataCategories`, `purpose` (a list) and `dataActions`, which elements take too |
| `provenance.yaml` | W3C PROV-O alignment: `ScanRun`, `CloudObservation`, `DerivationRun`, `InferenceRun`, `AgentSession`, `InterviewSession`, `ReviewSession` (`prov:Activity`); `SoftwareAgent`, `PersonAgent` (`prov:Agent`); `SourceRevision`, `SourceRegion`, `Rule` (`prov:Plan`), `ComponentFact`, `DataFlowFact`, `DataItemFact` (`prov:Entity`); `Answer` (a kind of `Fact`) |
| `threat.yaml` | `ThreatRecord` (the shared pattern), `Threat` (one STRIDE category on one element, with `threatStatus`, `controlEvidence` and the rules that set it), `LinddunThreat` (one LINDDUN category on an element or the whole diagram, with `propertyEvidence` and, on `U`, `Nr` and `Nc` threats, `interviewQuestion`), `ControlEvidence`, `PropertyEvidence` |
| `dpia.yaml` | `PersonalDataProcessing` (the DPIA facts of a `SendsDataTo` flow: lawful basis, Art. 9 condition, data subjects, retention, transfer), `Dpia`, `DpiaSlot` (status of one DPIA slot on one element, with `interviewQuestion` when unknown), `Recipient`, `Mitigation` |
| `control.yaml` | `Control` (one control with `controlKind`, `controlFamily`, `implementationStatus`, `interviewQuestion` while unknown, evidence and `frameworkMappings`), `FrameworkMapping`, `ControlReferencing` (mixin for policies and goals), `mitigatedBy` on `ThreatRecord`. See [docs/decisions/control-vocabulary.md](../docs/decisions/control-vocabulary.md) |
| `interview_goal.yaml` | `SlotTemplate`: a slot an interview goal adds (`slotName` = the `assertedSlot` of its answers, `slotTarget`, `valueKind`, `interviewQuestion`) ([DATAP-1062](https://dataparade.atlassian.net/browse/DATAP-1062)) |
| `well_architected.yaml` | Well-Architected goal ([DATAP-1063](https://dataparade.atlassian.net/browse/DATAP-1063)): `WellArchitectedPractice` (a best practice tied to a `pillar`), `PillarSlotTemplate` (a design question per pillar), `PillarAssessment` (status unknown, met, gap or not applicable, with `interviewQuestion` while unknown and `wasDerivedFrom` evidence) |
| `risk_rating.yaml` | `RiskRating` (the OWASP Risk Rating of one `Threat` or `LinddunThreat`: 16 factors 0–9 or unknown, derived likelihood, impact and severity, severity floor and ceiling) and `RiskFactorRating` (score, `factorSource`, and for an unknown factor `interviewQuestion` and `questionPriority`). See [docs/decisions/0.9.0-owasp-risk-rating.md](../docs/decisions/0.9.0-owasp-risk-rating.md) ([DATAP-916](https://dataparade.atlassian.net/browse/DATAP-916)) |
| `question.yaml` | `Question` (what the knowledge base asks, with `interviewQuestion`, `asserts` plus `assertedSlot`, status and `askPriority`), `ProposedAnswer` (an agent's proposal with rationale and cited `SourceRegion`s, pending, accepted, rejected or withdrawn), `QuestionEvent` (each step with actor and time; `not_answered` has no actor and no text, only an optional `referKind`). `Answer` in `provenance.yaml` is a kind of `Fact` and links to them ([DATAP-1079](https://dataparade.atlassian.net/browse/DATAP-1079)). See [docs/decisions/0.10.0-questions-and-proposals.md](../docs/decisions/0.10.0-questions-and-proposals.md) |
| `catalog.yaml` | Public alias catalog meta-schema (`PublicAliasCatalog`, `ExternalSystemCatalogEntry`) |

Property names are camelCase. Class names are PascalCase. Vocabulary values keep their own spelling, mostly snake_case.

`CodeElement` is omitted for v1 (use `Fact.location` for scan/cloud locators). Controlled vocabularies are imported from `../taxonomy/`.

## Fact vs Finding (not synonyms)

| Name | Means | In ontology? |
|------|--------|----------------|
| **Fact** | **Sourced assertion of a graph fact** — a learning record with mandatory immutable `source` (`FactSource`: `scan`, `cloud`, `derived`, `agent`, `interview`, `review`). Asserts an entity or association (`asserts`); optional `assertedSlot` / `assertedValue` for attribute fills. Entities (`System`, `Actor`, `SendsDataTo`, …) stay entities — not subclasses of Fact. Called **Discovery** before 0.9.0; on the OCSF wire it is still an *Architecture Discovery* record. | Yes — class `Fact` |
| **Finding** | Security-event / OCSF-ish record (GuardDuty, Security Lake, etc.). Not scanner output or interview answers. Do **not** map Fact → Finding. | Yes — class `Finding` |
| Kanbus issue type **"finding"** | Gold-review cards. Neither Fact nor OCSF Finding. | No — docs quarantine only |

Graph facts cite supporting Facts via `assertedBy` on the `Evidenced` mixin. Security-event citations use `findingRefs` → `Finding`.

`ScanFact` and its subclasses (`ComponentFact`, `DataFlowFact`, `DataItemFact`, `Threat`) are the scanner's records of what it found, with their own provenance. They are not subclasses of `Fact` (an open question in [docs/decisions/0.9.0-fact-source.md](../docs/decisions/0.9.0-fact-source.md)).

### Fact source rules (0.2+, sources extended in 0.9.0)

- `source` is **immutable after create** — never retcon `interview` → `scan`. Corrections use a new `Fact` with `supersedes`.
- Each source names the activity that generates it: `scan` → `ScanRun`, `cloud` → `CloudObservation`, `derived` → `DerivationRun`, `agent` → `AgentSession` (AI inference: its subclass `InferenceRun`), `interview` → `InterviewSession`, `review` → `ReviewSession`.
- Interview-sourced Facts require human `reviewer` + `rawEvidenceRef` to land in living KB.
- Agent-sourced Facts require human `reviewer` + `reviewedAt` (a rule on `Fact`); the agent only proposes. Accepting the proposal does not change the source.
- Source says who or what produced the Fact; method says how sure we are of each step that supports it. `provenanceMethod` (optional, `ProvenanceMethod`, defined next to `FactSource` in `core.yaml`) says how the value is known: `read_from_code`, `inferred`, `ambiguous`, `name_matched` or `confirmed_by_person`. `producedByRules` names the rules that fired. `confirmed_by_person` requires `reviewer` + `reviewedAt`, the person who confirmed it. See [docs/decisions/0.9.0-provenance-method.md](../docs/decisions/0.9.0-provenance-method.md).
- Scan-sourced identity wins conflicts; interview, cloud or agent assertions that would rewrite scan-known identity → escalate, do not land.
- For attribute values, stores usually let a person (`interview`, `review`) win over an accepted `agent` value, and that win over `scan` and `cloud`; unreviewed proposals win over nothing. That is store policy, not schema. See [docs/decisions/0.9.0-fact-source.md](../docs/decisions/0.9.0-fact-source.md).

## Edges

Do not treat all object properties as the same kind of graph edge:

| Kind | Slots | Shape |
|------|--------|--------|
| Dependency / routing | `interactsWith`, `uses`, `exposes`, `routesTo` | Simple object slots (lists of `NamedThing` ids). Ranges are intentionally broad in v0.1; tighten with `slot_usage` when real graphs show noise. |
| Data / privacy flow | `sendsDataTo` | Inlined list of `SendsDataTo` **association objects** (`source` / `target`, `dataCategories`, `purpose`, `assertedBy`). |

Query helpers and diagram generators ([DATAP-645](https://dataparade.atlassian.net/browse/DATAP-645)) must expand `SendsDataTo` rather than walking it like `interactsWith`.

See [DATAP-641](https://dataparade.atlassian.net/browse/DATAP-641), [DATAP-681](https://dataparade.atlassian.net/browse/DATAP-681), [DATAP-684](https://dataparade.atlassian.net/browse/DATAP-684).

## Boundaries

A `Boundary` is a node ([DATAP-913](https://dataparade.atlassian.net/browse/DATAP-913)). Each element has one `Inside` edge to its innermost boundary, and a boundary can be inside another boundary. Each edge carries `confidence` and `evidence` (file path, section, package, deployment config). Crossings are never stored. A flow crosses a boundary when its two ends are in different innermost boundaries; consumers calculate this.

A region boundary (`boundaryKind: region`, [DATAP-1071](https://dataparade.atlassian.net/browse/DATAP-1071)) is a country, cloud region or legal jurisdiction that other boundaries sit inside. It carries at least one of `countryCode` (ISO 3166-1 alpha-2, close to `dpv:hasCountry`), `cloudRegion` (the provider's region id, such as `eu-central-1`) and `jurisdiction` (an uppercase grouping such as `EEA`, close to `dpv:hasJurisdiction`). These slots are only allowed on region boundaries. When the code shows that data goes to another region but not which country, `countryCode` is `unknown` and the boundary carries the `interviewQuestion` that settles it, as an unknown LINDDUN threat does. Cross-border crossings are calculated like any other: a flow is cross-border when its two ends sit in different region boundaries, and each side's region is on its region boundary. A crossing that leaves a `jurisdiction` is a transfer out of it (`dpv:CrossBorderTransfer`).

## Threats

`threat.yaml` models the STRIDE threats the scanner writes ([DATAP-1010](https://dataparade.atlassian.net/browse/DATAP-1010)). A `Threat` is a `ScanFact`: one STRIDE category (`strideCategory`) on one component or data flow (`appliesTo`), with a `threatStatus` (unknown, mitigated or open), the code lines that set it (`controlEvidence`, each with `controlId`, `filePath` and `line`) and the rules involved (`producedByRules`, `statusRule`). A `Threat` exists for every category that applies, so it does not say a threat is present. `strideCategories` on `NamedThing` stays as the list of categories that apply to an element. Statuses that a person sets go in `triageStatus` (below).

LINDDUN privacy threats ([DATAP-575](https://dataparade.atlassian.net/browse/DATAP-575)) use the same pattern. Both record classes take the `ThreatRecord` mixin: `appliesTo`, `elementShape`, `threatStatus` (the one `ThreatStatus` enum, set by rules and evidence), `triageStatus` (`ThreatTriageStatus`, set by a person, with `reviewer` and `reviewedAt`) and `source` (`FactSource`, as on a `Fact`). A `LinddunThreat` adds `linddunCategory` (`L`, `I`, `Nr`, `D`, `Dd`, `U`, `Nc`) and `propertyEvidence`: the diagram properties that triggered it, each a `propertyPath` and `propertyValue`. It can also carry `controlEvidence`. It is not a `ScanFact`, because a coding agent (`agent`) or a person (`review`, `interview`) can propose one too. A rule-made one (`source: derived`, from a `DerivationRun` over diagram properties) must cite `producedByRules` and `propertyEvidence`. An agent-proposed one starts at triage `proposed` and needs `reviewer` and `reviewedAt` to leave it. `appliesTo` is optional, because a non-compliance threat can be about the whole diagram. A threat rules cannot evidence from code (`U`, `Nr`, `Nc`) has `threatStatus: unknown` and carries the question an interview asks to settle it in `interviewQuestion`; a rule keeps the slot off other threats. On a STRIDE `Threat`, `source` is optional and can only be `scan`. Elements list the LINDDUN categories that apply to them in `linddunCategories`, as they list STRIDE ones in `strideCategories`. Severity and the other triage fields wait for [DATAP-916](https://dataparade.atlassian.net/browse/DATAP-916). Mapping from the LINDDUN PRD: [docs/decisions/0.9.0-linddun-threats.md](../docs/decisions/0.9.0-linddun-threats.md).

## DPIA

`dpia.yaml` holds the terms a data protection impact assessment (GDPR Art. 35) needs, with LINDDUN as its privacy threat lens ([DATAP-1064](https://dataparade.atlassian.net/browse/DATAP-1064)). The per-flow facts are slots of the `PersonalDataProcessing` mixin that `SendsDataTo` takes, next to `dataCategories` and `purpose`: `lawfulBasis` (`LawfulBasis`, GDPR Art. 6), `specialCategoryCondition` (`SpecialCategoryCondition`, Art. 9), `dataSubjectCategories`, retention (`retentionDuration`, an ISO 8601 `retentionPeriod`, `retentionTrigger`, `retentionPolicy`) and transfer (`thirdCountry`, `transferMechanism`). A `Dpia` names what it `assesses` and holds the assessment-level slots: `recipients` (each with a `RecipientRole`), `necessityAssessment` and `necessityJustification`, `risks` (the ids of LINDDUN and STRIDE threat records) and `mitigations`. Its `dpiaSlots` give the status of each DPIA slot on each element: `unknown` with the `interviewQuestion` that settles it (the `LinddunThreat` slot, the same pattern), `answered` with the Facts in `assertedBy`, or `not_applicable`. Vocabulary values reuse W3C DPV and DPV-GDPR concepts. Reasoning and open questions: [docs/decisions/0.9.0-dpia.md](../docs/decisions/0.9.0-dpia.md).

## Provenance (W3C PROV)

`provenance.yaml` aligns DataParade provenance with [W3C PROV-O](https://www.w3.org/TR/prov-o/).

| DataParade | PROV |
|------------|------|
| `ScanRun`, `CloudObservation`, `DerivationRun`, `AgentSession` (and its subclass `InferenceRun`), `InterviewSession`, `ReviewSession` | `prov:Activity` (one per `FactSource` value) |
| `InferenceRun.wasInformedBy` | `prov:wasInformedBy` (the `ScanRun` it read) |
| CLI, AI inference, a coding agent over MCP (`SoftwareAgent`); a person (`PersonAgent`) | `prov:SoftwareAgent`, `prov:Person` |
| Pattern catalog, interview skill | `prov:Plan`, via `prov:qualifiedAssociation` / `prov:hadPlan` |
| `Rule` (scanner rule, id `<pack>/<rule>`); `ScanFact.producedByRules` | `prov:Plan`; shortcut for the `prov:hadPlan` of the association of the generating `ScanRun` (optional, multivalued) |
| `ComponentFact`, `DataFlowFact`, `DataItemFact` | `prov:Entity`, `prov:wasGeneratedBy` a `ScanRun`, `prov:wasDerivedFrom` their `SourceRegion`s |
| `Answer` | a `Fact` (`prov:Entity`), `prov:wasAttributedTo` a person, `supersedes` (`prov:wasRevisionOf`) the earlier answer |
| `Fact.assertedAt` / `supersedes` / `assertedBy` | `prov:generatedAtTime` / `prov:wasRevisionOf` / `prov:wasDerivedFrom` |
| `hasData` | `dpv:hasData`, values from the DataCategory (W3C DPV) vocabulary |

Code, infrastructure as code (Terraform) and cloud APIs share this model; `evidenceChannel` on a fact or source region says which one the evidence came from.
