# taxonomy/

Controlled vocabularies used by the schema. Prefer the word **vocabulary** in prose; this folder is `taxonomy/` (not an abbreviation).

Each file is a LinkML enum module imported by a schema module in `../schema/`:

| File | Enum | Use |
|------|------|-----|
| `data_category.yaml` | `DataCategory` | Kinds of data on `sends_data_to`, as W3C DPV / DPV-PD concepts (generated; see below) |
| `stride_category.yaml` | `StrideCategory` | STRIDE threat categories (S, T, R, I, D, E) that apply to an element (generated) |
| `data_action.yaml` | `DataAction` | What an element does with data: collect, store, disclose and so on, with DPV processing terms where they exist (generated) |
| `dfd3_shape.yaml` | `Dfd3Shape` | DFD3 shape of an element: external entity, process, data store, data flow, boundary (generated) |
| `boundary_kind.yaml` | `BoundaryKind` | Kind of `Boundary` node (generated) |
| `linddun_category.yaml` | `LinddunCategory` | LINDDUN privacy threat categories (L, I, Nr, D, Dd, U, Nc) of a `LinddunThreat` |
| `threat_status.yaml` | `ThreatStatus` | Status of a `Threat` or `LinddunThreat`: unknown, mitigated or open (generated) |
| `well_architected_pillar.yaml` | `WellArchitectedPillar` | The six cloud-neutral Well-Architected pillars, mapped to the AWS, Azure and Google Cloud frameworks |
| `pillar_assessment_status.yaml` | `PillarAssessmentStatus` | Status of a `PillarAssessment`: unknown, met, gap, not applicable |
| `threat_triage_status.yaml` | `ThreatTriageStatus` | Triage status a person sets on a `Threat` or `LinddunThreat`: proposed, confirmed, accepted risk, not applicable, false positive |
| `lawful_basis.yaml` | `LawfulBasis` | GDPR Art. 6(1) lawful basis of a flow, as DPV-GDPR concepts |
| `special_category_condition.yaml` | `SpecialCategoryCondition` | GDPR Art. 9(2) condition for special category data, as DPV-GDPR concepts |
| `data_subject_category.yaml` | `DataSubjectCategory` | Whose data a flow carries, as DPV data subject concepts |
| `retention_duration.yaml` | `RetentionDuration` | Kind of retention limit (transient, fixed period, until an event or date, indefinite, indeterminate), as DPV durations |
| `transfer_mechanism.yaml` | `TransferMechanism` | GDPR Chapter V mechanism for a third-country transfer, as DPV-GDPR concepts |
| `recipient_role.yaml` | `RecipientRole` | GDPR role of a recipient (controller, processor, …), as DPV concepts |
| `necessity_assessment.yaml` | `NecessityAssessment` | Conclusion of a DPIA's necessity and proportionality assessment |
| `measure_type.yaml` | `MeasureType` | Kind of DPIA mitigation: technical, organisational, legal, physical (DPV) |
| `slot_status.yaml` | `SlotStatus` | Status of an interview goal's slot: unknown, answered, not applicable |
| `question_status.yaml` | `QuestionStatus` | Status of a `Question`: open, proposed, answered, dismissed |
| `question_kind.yaml` | `QuestionKind` | Kind of a `Question`: general context, element property, flow categories, threat, other |
| `question_band.yaml` | `QuestionBand` | Priority band of a `Question`: high, medium, low |
| `proposal_status.yaml` | `ProposalStatus` | Status of a `ProposedAnswer`: pending, accepted, rejected, withdrawn |
| `question_event_kind.yaml` | `QuestionEventKind` | Kind of `QuestionEvent`: created, proposed, accepted, rejected, withdrawn, answered, reopened, dismissed, not_answered |
| `refer_kind.yaml` | `ReferKind` | What kind of source a person pointed to when they could not answer: role, team, organization, person, document, unknown. A closed list, no names of people |
| `control_kind.yaml` | `ControlKind` | Control terms shared by policies, goals and threat mitigations: encryption at rest, role-based access control, access review, … |
| `control_family.yaml` | `ControlFamily` | Family of a `Control`: identity and access, data protection, change management, … |
| `control_implementation_status.yaml` | `ControlImplementationStatus` | Status of a `Control`: unknown, implemented, partially implemented, planned, not implemented, not applicable |
| `control_framework.yaml` | `ControlFramework`, `Soc2CriteriaSeries`, `WellArchitectedSecurityQuestion` | Frameworks a `Control` maps to, and the SOC 2 and Well-Architected security ids (ids and short titles only) |
| `owasp_risk_rating.yaml` | `OwaspLevel`, `OwaspSeverity`, `ImpactBasis` | OWASP Risk Rating levels (low, medium, high), overall severity (note to critical) and impact basis of a `RiskRating` (hand-edited, from the OWASP method) |
| `purpose.yaml` | `Purpose` | Why a flow exists, with W3C DPV purposes as `meaning` / `close_mappings` and the app values that collapse onto each term as `aliases` |
| `actor_kind.yaml` | `ActorKind` | Person / role / persona |
| `external_system_category.yaml` | `ExternalSystemCategory` | Rollup bucket for `ExternalSystem` |

These are often hierarchical (`DataCategory` uses `is_a` on permissible values). Customer-specific terms stay closed. Public seed **aliases** (package → system) belong in `../catalog/`, not here.

`data_category.yaml` is generated, not hand-edited. Its values are W3C [DPV](https://w3id.org/dpv) (`dpv:`) and [DPV-PD](https://w3id.org/dpv/pd) (`pd:`) concepts plus DataParade's finer `dpx:` concepts, from the scanner's `patterns/personal-data-taxonomy.yaml`. Regenerate it with `node scripts/data-categories/generate-data-category-catalog.mjs --ontology-data-category-yaml <path to this file>` in the DataParade monorepo ([DATAP-961](https://dataparade.atlassian.net/browse/DATAP-961)).

`stride_category.yaml`, `data_action.yaml`, `dfd3_shape.yaml` and `boundary_kind.yaml` are generated from the scanner too ([DATAP-1005](https://dataparade.atlassian.net/browse/DATAP-1005)), and so is `threat_status.yaml` ([DATAP-1010](https://dataparade.atlassian.net/browse/DATAP-1010)). The scanner has no list of threat statuses in the STRIDE rule pack, so the values come from its `ThreatStatus` type, and the script fails when the pack and the type disagree. Each file's header names the scanner file and git ref it came from. Regenerate all five with `node scripts/ontology-vocabularies/generate-ontology-vocabularies.mjs --scanner <scanner checkout> --ontology-taxonomy-dir <path to this folder>` in the DataParade monorepo. The DFD3 and boundary vocabularies come from scanner branches that are not merged yet, so regenerate them when those merge. The `region` boundary kind is hand-added ([DATAP-1071](https://dataparade.atlassian.net/browse/DATAP-1071)) until the scanner's `BOUNDARY_KINDS` has it; add it there before regenerating, or regeneration drops it.

`linddun_category.yaml` is hand-edited, from the LINDDUN PRD in the monorepo and [linddun.org](https://linddun.org), because there is no LINDDUN rule catalog to generate it from yet ([DATAP-575](https://dataparade.atlassian.net/browse/DATAP-575)). Generate it once the catalog exists, as `stride_category.yaml` is. `threat_triage_status.yaml` is hand-edited too, from the PRD's threat lifecycle: it holds what a person decides, which no scanner type has.

The four `control_*.yaml` files are hand-edited ([DATAP-1065](https://dataparade.atlassian.net/browse/DATAP-1065)). `mappings/control_kind_frameworks.yaml` gives each `ControlKind` its family and its NIST Privacy Framework 1.1 (the reference crosswalk, empty where no subcategory fits), SOC 2 and Well-Architected references; `tests/test_control_vocabulary.py` keeps it in step with the vocabularies. The framework files hold ids and titles DataParade wrote, never the frameworks' criteria text. The reasoning is in [docs/decisions/control-vocabulary.md](../docs/decisions/control-vocabulary.md).
`linddun_category.yaml` is hand-edited, from the LINDDUN PRD in the monorepo and [linddun.org](https://linddun.org), because there is no LINDDUN rule catalog to generate it from yet ([DATAP-575](https://dataparade.atlassian.net/browse/DATAP-575)). Generate it once the catalog exists, as `stride_category.yaml` is. `threat_triage_status.yaml` is hand-edited too, from the PRD's threat lifecycle: it holds what a person decides, which no scanner type has.

The DPIA vocabularies (`lawful_basis.yaml` to `slot_status.yaml` in the table) are hand-edited ([DATAP-1064](https://dataparade.atlassian.net/browse/DATAP-1064)). Their values name W3C DPV or DPV-GDPR (`eu-gdpr:`) concepts, and `aliases` hold the DataParade app's values where they differ; `tests/test_dpia.py` checks both. None has an `unknown` or `other` value: an unknown is a `DpiaSlot` with status `unknown`. See [docs/decisions/0.9.0-dpia.md](../docs/decisions/0.9.0-dpia.md).

`purpose.yaml` is hand-edited. `mappings/app_processing_purposes.yaml` maps each of the DataParade app's processing purposes to a `Purpose` value, or marks it as an open question. It is a lookup table, not a LinkML module, so the `taxonomy/*.yaml` globs skip it; `tests/test_purpose_taxonomy.py` keeps it in step with `purpose.yaml`. The reasoning is in [docs/decisions/0.9.0-purposes.md](../docs/decisions/0.9.0-purposes.md) ([DATAP-1037](https://dataparade.atlassian.net/browse/DATAP-1037)).

See [DATAP-654](https://dataparade.atlassian.net/browse/DATAP-654).
