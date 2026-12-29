# 1.0.0 — DATAP-1108 (unreleased)

Breaking: every property name is camelCase ([DATAP-1108](https://dataparade.atlassian.net/browse/DATAP-1108)). There are no aliases for the old names. Read [docs/migrations/1.0.0.md](docs/migrations/1.0.0.md) first.

### Changed

- Every property name with more than one word is camelCase. The table below lists each one. A value that names a property changes too: `assertedSlot`, `slotName` and the `DpiaSlotName` values `dataCategories`, `dataSubjectCategories`, `lawfulBasis` and `specialCategoryCondition`.
- `purpose` is a list, also when there is one purpose.
- `dataActions` is on assets and third parties only. It was on every `NamedThing`.
- The reference docs have a folder each for classes, slots, enums and types, because `boundaryKind` and `BoundaryKind` are the same file name on a file system that ignores case. Links to pages under `docs/reference/ontology/` change.
- `FactSource` on the OCSF wire has no `ai` either. The OCSF field names do not change.

### Added

- `System`, `Container` and `Component` take `dataCategories`, `purpose`, `dataSubjectCategories` and `retentionPeriod`. `ExternalSystem` takes `dataCategories`, `purpose`, `lawfulBasis` and `retentionPeriod`. `Actor` takes `purpose`.
- A `retentionPeriod` without a `retentionDuration` means a fixed period.

### Removed

| Removed | Was | Use |
| --- | --- | --- |
| `Discovery` | deprecated class | `Fact` |
| `ai` | deprecated `FactSource` value | `agent` |
| `AnswerSource` | deprecated enum | `FactSource` |
| `discovery_source` | deprecated property | `factSource` |
| `answer_source` | deprecated property | `source` |
| `was_revision_of` | deprecated property | `supersedes` |

### Renamed properties

| Old name | New name |
| --- | --- |
| `about_question` | `aboutQuestion` |
| `accepted_proposal` | `acceptedProposal` |
| `ai_inference` | `aiInference` |
| `answer_action` | `answerAction` |
| `answer_id` | `answerId` |
| `answer_part` | `answerPart` |
| `answer_targets` | `answerTargets` |
| `answered_by` | `answeredBy` |
| `answers_question` | `answersQuestion` |
| `applies_to` | `appliesTo` |
| `ask_priority` | `askPriority` |
| `ask_priority_band` | `askPriorityBand` |
| `asserted_at` | `assertedAt` |
| `asserted_by` | `assertedBy` |
| `asserted_slot` | `assertedSlot` |
| `asserted_value` | `assertedValue` |
| `assessment_status` | `assessmentStatus` |
| `boundary_kind` | `boundaryKind` |
| `brief_sha` | `briefSha` |
| `canonical_name` | `canonicalName` |
| `catalog_hash` | `catalogHash` |
| `cli_version` | `cliVersion` |
| `cloud_framework` | `cloudFramework` |
| `cloud_region` | `cloudRegion` |
| `commit_sha` | `commitSha` |
| `component_type` | `componentType` |
| `config_hash` | `configHash` |
| `container_kind` | `containerKind` |
| `control_evidence` | `controlEvidence` |
| `control_family` | `controlFamily` |
| `control_id` | `controlId` |
| `control_kind` | `controlKind` |
| `country_code` | `countryCode` |
| `created_at` | `createdAt` |
| `data_actions` | `dataActions` |
| `data_categories` | `dataCategories` |
| `data_subject_categories` | `dataSubjectCategories` |
| `deployed_on` | `deployedOn` |
| `dfd3_shape` | `dfd3Shape` |
| `dpia_slot` | `dpiaSlot` |
| `dpia_slots` | `dpiaSlots` |
| `ease_of_discovery` | `easeOfDiscovery` |
| `ease_of_exploit` | `easeOfExploit` |
| `edited_from_proposal` | `editedFromProposal` |
| `element_shape` | `elementShape` |
| `end_line` | `endLine` |
| `ended_at_time` | `endedAtTime` |
| `event_actor` | `eventActor` |
| `event_answers` | `eventAnswers` |
| `event_kind` | `eventKind` |
| `event_proposal` | `eventProposal` |
| `evidence_channel` | `evidenceChannel` |
| `evidence_kind` | `evidenceKind` |
| `evidence_ref` | `evidenceRef` |
| `fact_id` | `factId` |
| `fact_source` | `factSource` |
| `factor_score` | `factorScore` |
| `factor_source` | `factorSource` |
| `file_path` | `filePath` |
| `financial_damage` | `financialDamage` |
| `finding_refs` | `findingRefs` |
| `flow_type` | `flowType` |
| `framework_mappings` | `frameworkMappings` |
| `framework_refs` | `frameworkRefs` |
| `generated_at_time` | `generatedAtTime` |
| `git_branch` | `gitBranch` |
| `had_plan` | `hadPlan` |
| `has_data` | `hasData` |
| `identity_key` | `identityKey` |
| `impact_basis` | `impactBasis` |
| `impact_level` | `impactLevel` |
| `impact_score` | `impactScore` |
| `implementation_status` | `implementationStatus` |
| `import_fragments` | `importFragments` |
| `in_portfolio` | `inPortfolio` |
| `in_revision` | `inRevision` |
| `in_scope` | `inScope` |
| `infrastructure_kind` | `infrastructureKind` |
| `interacts_with` | `interactsWith` |
| `interview_question` | `interviewQuestion` |
| `intrusion_detection` | `intrusionDetection` |
| `lawful_basis` | `lawfulBasis` |
| `likelihood_level` | `likelihoodLevel` |
| `likelihood_score` | `likelihoodScore` |
| `linddun_categories` | `linddunCategories` |
| `linddun_category` | `linddunCategory` |
| `loss_of_accountability` | `lossOfAccountability` |
| `loss_of_availability` | `lossOfAvailability` |
| `loss_of_confidentiality` | `lossOfConfidentiality` |
| `loss_of_integrity` | `lossOfIntegrity` |
| `mapping_relation` | `mappingRelation` |
| `mcp_client` | `mcpClient` |
| `measure_type` | `measureType` |
| `mitigated_by` | `mitigatedBy` |
| `necessity_assessment` | `necessityAssessment` |
| `necessity_justification` | `necessityJustification` |
| `node_kind` | `nodeKind` |
| `non_compliance_exposure` | `nonComplianceExposure` |
| `occurrence_count` | `occurrenceCount` |
| `ocsf_category` | `ocsfCategory` |
| `ocsf_class_uid` | `ocsfClassUid` |
| `on_behalf_of` | `onBehalfOf` |
| `pack_version` | `packVersion` |
| `part_id` | `partId` |
| `part_text` | `partText` |
| `privacy_violation` | `privacyViolation` |
| `produced_by_rules` | `producedByRules` |
| `project_name` | `projectName` |
| `property_evidence` | `propertyEvidence` |
| `property_path` | `propertyPath` |
| `property_value` | `propertyValue` |
| `proposal_status` | `proposalStatus` |
| `proposed_at` | `proposedAt` |
| `proposed_by` | `proposedBy` |
| `proposed_value` | `proposedValue` |
| `provenance_method` | `provenanceMethod` |
| `qualified_association` | `qualifiedAssociation` |
| `question_key` | `questionKey` |
| `question_kind` | `questionKind` |
| `question_parts` | `questionParts` |
| `question_priority` | `questionPriority` |
| `question_status` | `questionStatus` |
| `raised_by_source` | `raisedBySource` |
| `raw_evidence_ref` | `rawEvidenceRef` |
| `recipient_role` | `recipientRole` |
| `refer_kind` | `referKind` |
| `reputation_damage` | `reputationDamage` |
| `retention_duration` | `retentionDuration` |
| `retention_period` | `retentionPeriod` |
| `retention_policy` | `retentionPolicy` |
| `retention_trigger` | `retentionTrigger` |
| `reviewed_at` | `reviewedAt` |
| `root_commit_sha` | `rootCommitSha` |
| `routes_to` | `routesTo` |
| `runs_on` | `runsOn` |
| `scan_root` | `scanRoot` |
| `scanner_commit` | `scannerCommit` |
| `scanner_control_ids` | `scannerControlIds` |
| `scanner_version` | `scannerVersion` |
| `sends_data_to` | `sendsDataTo` |
| `severity_ceiling` | `severityCeiling` |
| `severity_floor` | `severityFloor` |
| `skill_sha` | `skillSha` |
| `slot_name` | `slotName` |
| `slot_status` | `slotStatus` |
| `slot_target` | `slotTarget` |
| `slot_template` | `slotTemplate` |
| `slot_templates` | `slotTemplates` |
| `special_category_condition` | `specialCategoryCondition` |
| `start_line` | `startLine` |
| `started_at_time` | `startedAtTime` |
| `status_rule` | `statusRule` |
| `stride_categories` | `strideCategories` |
| `stride_category` | `strideCategory` |
| `structure_graph` | `structureGraph` |
| `sub_type` | `subType` |
| `target_scope` | `targetScope` |
| `third_country` | `thirdCountry` |
| `threat_agent_motive` | `threatAgentMotive` |
| `threat_agent_opportunity` | `threatAgentOpportunity` |
| `threat_agent_size` | `threatAgentSize` |
| `threat_agent_skill_level` | `threatAgentSkillLevel` |
| `threat_status` | `threatStatus` |
| `transfer_mechanism` | `transferMechanism` |
| `triage_status` | `triageStatus` |
| `value_enum` | `valueEnum` |
| `value_kind` | `valueKind` |
| `value_when_proposed` | `valueWhenProposed` |
| `vulnerability_awareness` | `vulnerabilityAwareness` |
| `was_associated_with` | `wasAssociatedWith` |
| `was_attributed_to` | `wasAttributedTo` |
| `was_derived_from` | `wasDerivedFrom` |
| `was_generated_by` | `wasGeneratedBy` |
| `was_informed_by` | `wasInformedBy` |

# [0.10.0](https://github.com/DataParade-io/ontology/compare/v0.9.0...v0.10.0) (2026-12-21)


### Features

* **schema:** questions, proposed answers and decision events (DATAP-1079) ([#20](https://github.com/DataParade-io/ontology/issues/20)) ([48a91e5](https://github.com/DataParade-io/ontology/commit/48a91e5f6b4d2b6215eec257e95b54837165bbd6))

# 0.10.0 — DATAP-1079 (unreleased)

Questions, proposed answers, answers and decision events in the ontology, so the knowledge base (`questions.json`) and the app's discovery drafts (`record_discovery`) use the same terms. Additive, except that `Answer` is now a `Fact`. Read [docs/decisions/0.10.0-questions-and-proposals.md](docs/decisions/0.10.0-questions-and-proposals.md), which maps both onto the terms field by field.

### Added

- `schema/question.yaml` ([DATAP-1079](https://dataparade.atlassian.net/browse/DATAP-1079), epic [DATAP-1074](https://dataparade.atlassian.net/browse/DATAP-1074)): `Question` (text, kind, subject as `asserts` plus `asserted_slot`, the rule that raised it as `<pack>/<rule>`, status, `ask_priority`), `ProposedAnswer` (one agent's proposal for one target: value, rationale, cited `SourceRegion`s, who proposed, when, status pending, accepted, rejected or withdrawn, and the reviewer) and `QuestionEvent` (created, proposed, accepted, rejected, withdrawn, answered, reopened, dismissed, each with its actor and time; a `prov:Activity`). The events are the record; `question_status` and `proposal_status` are derived summaries. One proposal model covers both the questions `kb next` raises and an agent's `record_discovery` proposal for one property of one element.
- `Answer` gains `answers_question`, `accepted_proposal` and `edited_from_proposal` (set when a person changed the value while accepting). An edited accept is the person's own answer, `source: review`, and the proposal keeps the agent's value; an unedited accept is `source: agent` with the person as `reviewer`.
- Vocabularies `QuestionStatus`, `QuestionKind`, `QuestionBand`, `ProposalStatus` and `QuestionEventKind` in `taxonomy/`.
- Examples and tests: `tests/test_questions.py`, `Question-*`, `ProposedAnswer-*`, `QuestionEvent-*` and `Answer-*` in `tests/data/`.

### Changed

- **`Answer` is a kind of `Fact`** (was a separate `prov:Entity`). It inherits `source`, `asserted_at`, `reviewer`, `reviewed_at` and `supersedes`, and the rule that an agent Fact has a reviewer. `answer_source` and `was_revision_of` are deprecated in favour of `source` and `supersedes`; `Answer` uses `asserted_at` in place of `generated_at_time`. Not additive for `Answer` records: see [docs/migrations/0.10.0.md](docs/migrations/0.10.0.md).
- Decisions by Ryan Porter, 21 Dec 2026, are recorded in the [decision note](docs/decisions/0.10.0-questions-and-proposals.md): rule ids are `<pack>/<rule>`, `withdrawn` stays, a person may edit a value when accepting (and then `source` is `review`), one proposal answers one target, rank history stays in `questions.json`.

Not modelled on purpose: the rank, rank history, signals and reranker decisions of `questions.json` (recomputed by `kb next`). Hand rankings are an evaluation file, not ontology terms.

# [0.9.0](https://github.com/DataParade-io/ontology/compare/v0.8.0...v0.9.0) (2026-12-15)


### Bug Fixes

* **ocsf:** stamp ontology_version from schema/ontology.yaml and fail CI on drift (DATAP-1037) ([09c981a](https://github.com/DataParade-io/ontology/commit/09c981a4d38c7328c8a18d43eeea611aeed843b1))
* **schema:** make System.in_scope the confirmed scope text, not a boolean ([c6da36e](https://github.com/DataParade-io/ontology/commit/c6da36ebb9a809aa3cca2acbf87d5b796945caea)), closes [#4](https://github.com/DataParade-io/ontology/issues/4)


### Features

* **schema:** DPIA vocabularies and slots — lawful basis, retention, data subjects (DATAP-1064) ([#17](https://github.com/DataParade-io/ontology/issues/17)) ([631b8f7](https://github.com/DataParade-io/ontology/commit/631b8f7b3303609cd3082ee38fb9bc6b4e7f34aa))
* **schema:** Fact and FactSource with agent, ai and review sources (DATAP-1037, DATAP-894) ([252f2c8](https://github.com/DataParade-io/ontology/commit/252f2c8a038aed2618e44184f9897f67c31d9c9b))
* **schema:** LINDDUN threat records sharing the STRIDE threat pattern (DATAP-575) ([#10](https://github.com/DataParade-io/ontology/issues/10)) ([9fa3226](https://github.com/DataParade-io/ontology/commit/9fa32264e5b4b2165ea02538185b61ba224f515b))
* **schema:** make ai a deprecated alias of the agent FactSource ([63d82f7](https://github.com/DataParade-io/ontology/commit/63d82f78f80d51507923cca6d50f34484da9fa31))
* **schema:** OWASP risk rating of threat records with question priority (DATAP-916) ([#14](https://github.com/DataParade-io/ontology/issues/14)) ([5976e43](https://github.com/DataParade-io/ontology/commit/5976e433c342702b9c440eda53389981cbe2b232))
* **schema:** record how a Fact is known — ProvenanceMethod (DATAP-1059) ([#11](https://github.com/DataParade-io/ontology/issues/11)) ([608e7ec](https://github.com/DataParade-io/ontology/commit/608e7ecc3ef26923ffadfcdd1cf7576bd7e46320))
* **schema:** region (jurisdiction) trust-boundary kind for cross-border flows (DATAP-1071) ([#12](https://github.com/DataParade-io/ontology/issues/12)) ([a6576bf](https://github.com/DataParade-io/ontology/commit/a6576bf32bfa3fc4926c87d675a8213d9e68830d))
* **schema:** shared Control concept and control vocabulary with SOC 2 and Well-Architected references (DATAP-1065) ([#16](https://github.com/DataParade-io/ontology/issues/16)) ([4ec285b](https://github.com/DataParade-io/ontology/commit/4ec285bc724d5cd8ae3d2bcc86a27c87e337ad52))
* **schema:** Well-Architected goal pillars, slot templates and pillar assessments (DATAP-1063) ([#15](https://github.com/DataParade-io/ontology/issues/15)) ([bcde090](https://github.com/DataParade-io/ontology/commit/bcde090db906175e5e6168085e969ce952b4df52))
* **taxonomy:** reconcile Purpose with the app's processing purposes, grounded in DPV (DATAP-1037) ([3f6ec64](https://github.com/DataParade-io/ontology/commit/3f6ec64e6a509ce8f1df7c454bb05409650bbde4))

# 0.9.0 — DATAP-1037, DATAP-575 (unreleased)

Agent source for Facts, one source enum, purposes reconciled with the app, LINDDUN threat records next to STRIDE, and OCSF version pins that follow the schema. Additive: 0.8.0 data stays valid. Read the [migration note](docs/migrations/0.9.0.md).

### Added

- `FactSource` values `agent` (a model's proposal, from a coding agent over MCP or AI inference; needs `reviewer` and `reviewed_at`) and `review` (a person's direct edit), next to `scan`, `cloud` and `interview`. `ai` ([DATAP-894](https://dataparade.atlassian.net/browse/DATAP-894)) is accepted as a deprecated alias of `agent` (decided by the lead on the owner's delegation (2026-12-15): kept so older data stays readable; new data uses `agent`). Mapping from the app's provenance values and the reasoning are in [docs/decisions/0.9.0-fact-source.md](docs/decisions/0.9.0-fact-source.md).
- Well-Architected interview goal terms ([DATAP-1063](https://dataparade.atlassian.net/browse/DATAP-1063)): `WellArchitectedPillar` (six cloud-neutral pillars mapped to AWS, Azure and Google Cloud), `SlotTemplate` and `PillarSlotTemplate`, `WellArchitectedPractice`, `PillarAssessment` with `PillarAssessmentStatus`, and 16 starter slot templates in `catalog/well_architected_slot_templates.yaml`. See [docs/decisions/0.9.0-well-architected.md](docs/decisions/0.9.0-well-architected.md).
- `AgentSession` (`prov:Activity`, with `mcp_client`) and its subclass `InferenceRun` (with `was_informed_by`); `fact_source` on every activity.
- How a Fact is known ([DATAP-1059](https://dataparade.atlassian.net/browse/DATAP-1059)): new `ProvenanceMethod` vocabulary (`read_from_code`, `inferred`, `ambiguous`, `name_matched`, `confirmed_by_person`), defined next to `FactSource` in `core.yaml`, and an optional `Fact.provenance_method`. Source says who or what produced the Fact; method says how sure we are of each step that supports it. `Fact` also takes `produced_by_rules`, the rules that fired (the `ScanFact` slot from [DATAP-1009](https://dataparade.atlassian.net/browse/DATAP-1009)). `confirmed_by_person` needs `reviewer` and `reviewed_at`. The OCSF `dataparade` object gains both fields as optional. The vocabulary is meant for per-hop provenance later ([DATAP-1057](https://dataparade.atlassian.net/browse/DATAP-1057)). Reasoning: [docs/decisions/0.9.0-provenance-method.md](docs/decisions/0.9.0-provenance-method.md).
- `Purpose`: 11 values the app already uses (`technical_service_provision`, `authentication`, `payment_processing`, `customer_management`, `customer_support`, `transactional_messaging`, `performance_monitoring`, `advertising`, `direct_marketing`, `fraud_prevention`, `backup_recovery`), DPV 2.3 `meaning` or `close_mappings` on every value, and `aliases` for the app values that collapse. The app mapping, with nine open questions, is in [docs/decisions/0.9.0-purposes.md](docs/decisions/0.9.0-purposes.md) and `taxonomy/mappings/app_processing_purposes.yaml`.
- LINDDUN threat records ([DATAP-575](https://dataparade.atlassian.net/browse/DATAP-575)): `LinddunThreat`, with `linddun_category` (new `LinddunCategory` vocabulary: `L`, `I`, `Nr`, `D`, `Dd`, `U`, `Nc`), `threat_status`, `property_evidence` (new `PropertyEvidence`: `property_path`, `property_value`) and a required `source` (`FactSource`). A rule-made one (`source: derived`) must cite `produced_by_rules` and `property_evidence`. An agent-proposed one starts at triage `proposed` and needs `reviewer` and `reviewed_at` to leave it. A threat rules cannot evidence from code (`U`, `Nr`, `Nc`) has status `unknown` and carries the question that settles it in the optional `interview_question`. It shares the new `ThreatRecord` mixin (`applies_to`, `element_shape`, `threat_status`, `triage_status`, `source`, `reviewer`, `reviewed_at`) and the `ThreatStatus` enum with the STRIDE `Threat`.
- `triage_status` on STRIDE and LINDDUN threats (new `ThreatTriageStatus` vocabulary: `proposed`, `confirmed`, `accepted_risk`, `not_applicable`, `false_positive`), next to `threat_status`, which is unchanged. Severity comes from the OWASP risk rating below ([DATAP-916](https://dataparade.atlassian.net/browse/DATAP-916)); mitigation and the other triage fields are not in the schema yet.
- OWASP risk rating of threat records ([DATAP-916](https://dataparade.atlassian.net/browse/DATAP-916)): `RiskRating` rates one `Threat` or `LinddunThreat` (`rates`) with the 16 OWASP factors, each a `RiskFactorRating` (`factor_score` 0–9, absent when unknown; `factor_source`; `answered_by` for interview scores; `reviewer` and `reviewed_at` for agent scores, as on an agent Fact), the derived likelihood, impact and `severity` (new `OwaspLevel`, `OwaspSeverity` and `ImpactBasis` vocabularies; the OWASP matrix is enforced), and `severity_floor` / `severity_ceiling` while factors are unknown. An unknown factor can carry `interview_question` and `question_priority` (the largest severity change answering it could cause). The hand-ranking of questions ([DATAP-1061](https://dataparade.atlassian.net/browse/DATAP-1061)) is a documented extension point on `RiskFactorRating`, without levels. See [docs/decisions/0.9.0-owasp-risk-rating.md](docs/decisions/0.9.0-owasp-risk-rating.md).
- `FactSource` value `derived` (a deterministic rule over diagram properties, generated by the new `DerivationRun` activity); the LINDDUN PRD's `rule` source maps to it.
- `linddun_categories` on elements, mirroring `stride_categories`.
- `BoundaryKind` value `region` ([DATAP-1071](https://dataparade.atlassian.net/browse/DATAP-1071)): a country, cloud region or legal jurisdiction that other boundaries sit inside, so cross-border flows can be found. `Boundary` gains `country_code` (ISO 3166-1 alpha-2, or `unknown` with an `interview_question`), `cloud_region` and `jurisdiction`, allowed only on region boundaries. The hand-added value must also go into the scanner's `BOUNDARY_KINDS`.
- Mapping from the LINDDUN PRD: [docs/decisions/0.9.0-linddun-threats.md](docs/decisions/0.9.0-linddun-threats.md).
- DPIA terms ([DATAP-1064](https://dataparade.atlassian.net/browse/DATAP-1064)) in `schema/dpia.yaml`: the `PersonalDataProcessing` mixin on `SendsDataTo` (`lawful_basis`, `special_category_condition`, `data_subject_categories`, `retention_duration`, `retention_period`, `retention_trigger`, `retention_policy`, `third_country`, `transfer_mechanism`); `Dpia` (`assesses`, `recipients`, `necessity_assessment`, `necessity_justification`, `risks` and `mitigations` citing LINDDUN and STRIDE threat records); and `DpiaSlot`, the status of one DPIA slot on one element (`unknown` with an `interview_question`, `answered` with the Facts in `asserted_by`, or `not_applicable`). New vocabularies, on W3C DPV and DPV-GDPR: `LawfulBasis`, `SpecialCategoryCondition`, `DataSubjectCategory`, `RetentionDuration`, `TransferMechanism`, `RecipientRole`, `NecessityAssessment`, `MeasureType`, `SlotStatus`. Reasoning and open questions: [docs/decisions/0.9.0-dpia.md](docs/decisions/0.9.0-dpia.md).
- Shared controls ([DATAP-1065](https://dataparade.atlassian.net/browse/DATAP-1065)): `Control` (`control_kind`, `control_family`, `implementation_status`, `interview_question` while `unknown`, `covers`, evidence, `framework_mappings`) and `FrameworkMapping` in the new `schema/control.yaml`; vocabularies `ControlKind`, `ControlFamily`, `ControlImplementationStatus`, `ControlFramework` (SOC 2 TSC, AWS Well-Architected security, room for ISO/IEC 27001 Annex A and NIST CSF 2.0), with SOC 2 series and Well-Architected security question ids; the NIST Privacy Framework 1.1 (`nist_privacy_framework_1_1`) as the reference crosswalk, with its subcategory ids on each control kind where one fits; `mitigated_by` on `ThreatRecord`; the `ControlReferencing` mixin for policies and goals. Default references per control kind: `taxonomy/mappings/control_kind_frameworks.yaml`. Reasoning: [docs/decisions/control-vocabulary.md](docs/decisions/control-vocabulary.md).
- `scripts/sync-version.py` and `tests/` (version drift, OCSF wire format, synthetic LinkML examples, purpose mapping, threat records), run in `validate.yml`.

### Changed

- `Discovery` renamed to `Fact` and `DiscoverySource` to `FactSource` (confirmed by Ryan on 2026-12-15). `answer_source` now ranges over `FactSource`.
- OCSF `dataparade.source` enum gains `derived`, `agent`, `ai` (deprecated alias of `agent`) and `review`; agent records need `reviewer` and `reviewed_at`.
- STRIDE `Threat` takes the `ThreatRecord` mixin. Its slots are unchanged, apart from an optional `source` that can only be `scan`.
- `System.in_scope` is a string (the confirmed scope text) instead of a boolean, matching dataparade-cli and the knowledge base records (decided by the lead on the owner's delegation (2026-12-15): kept, because scope is often partial (e.g. one sub-application)).

### Fixed

- `generated/ocsf-discovery.schema.json`, `ocsf/pin.yaml` and the extension manifest said ontology `0.3.0` in every release since 0.3.0, so the schema rejected records written by the CLI. They now carry the version in `schema/ontology.yaml`, set by the release job, and CI fails if they drift.

### Deprecated (still valid)

- Class `Discovery`, slot `discovery_source`, enum `AnswerSource`, and the name `DiscoverySource`, which is now an alias of `FactSource`.

### Unchanged on purpose

- OCSF wire names: `Architecture Discovery` (`class_uid` 900101), `record_kind: discovery`, extension `dataparade_discovery` `1.0.0`, file `generated/ocsf-discovery.schema.json`. dataparade-cli checks these exactly.

# [0.8.0](https://github.com/DataParade-io/ontology/compare/v0.7.0...v0.8.0) (2026-12-10)


### Features

* **schema:** add Threat and ControlEvidence for STRIDE threat records (DATAP-1010) ([8132b96](https://github.com/DataParade-io/ontology/commit/8132b96ae53ea55c173c5ad4939da05a404d1e5e))

# [0.7.0](https://github.com/DataParade-io/ontology/compare/v0.6.0...v0.7.0) (2026-12-09)


### Features

* **schema:** Rule class and fact-to-rule provenance (DATAP-1005) ([6eb3f5e](https://github.com/DataParade-io/ontology/commit/6eb3f5ef2eeb7adb57e882bc212bfa759c26f656))

# [0.6.0](https://github.com/DataParade-io/ontology/compare/v0.5.0...v0.6.0) (2026-12-09)


### Features

* **schema:** add external_actor boundary kind (DATAP-913) ([d2beaf4](https://github.com/DataParade-io/ontology/commit/d2beaf4d32de31bfdf7685d3b279ac93897ac716))
* **schema:** trust_boundary node and inside edge (DATAP-913) ([cc3a607](https://github.com/DataParade-io/ontology/commit/cc3a6078aaab0d132537bce51e12bf1d7a76b990))
* **taxonomy:** add STRIDE, data action, DFD3 shape and boundary kind vocabularies (DATAP-1005) ([22eb4ce](https://github.com/DataParade-io/ontology/commit/22eb4ced9eb31b5548c9d49213082634b418d990))

# [0.5.0](https://github.com/DataParade-io/ontology/compare/v0.4.0...v0.5.0) (2026-12-01)


### Features

* **schema:** align provenance with W3C PROV-O (DATAP-952) ([#3](https://github.com/DataParade-io/ontology/issues/3)) ([037fb49](https://github.com/DataParade-io/ontology/commit/037fb49e9d5df00f598430a98adc807b679aa050))

# [0.4.0](https://github.com/DataParade-io/ontology/compare/v0.3.0...v0.4.0) (2026-11-30)


### Features

* **taxonomy:** DataCategory values are W3C DPV concepts (DATAP-961) ([#2](https://github.com/DataParade-io/ontology/issues/2)) ([54815a3](https://github.com/DataParade-io/ontology/commit/54815a31e5a1b5e810be59d894cb89a6a4020307))

# Changelog

## 0.3.0 — DATAP-696

**OCSF Architecture Discovery extension** — wire format for Discoveries in OCSF lake/interchange (OCSF base **1.7.0**).

### Added

- `ocsf/` — extension manifest (`extension/dataparade_discovery.json`), pins (`pin.yaml`), README (field table + Finding↔Discovery join rules)
- `generated/ocsf-discovery.schema.json` — JSON Schema for Architecture Discovery records (`class_uid` 900101)
- Architecture category `9001` / class `900101` — distinct from OCSF Finding category `2`

### Unchanged

- LinkML `Discovery` / `Finding` classes in `schema/core.yaml` (semantic model from 0.2.0)
- Taxonomy enums

## 0.2.0 — DATAP-684

**Discovery reshape** per [DATAP-681](https://dataparade.atlassian.net/browse/DATAP-681): sourced assertion of a graph fact (not scanner-only).

### Added

- `DiscoverySource` enum: `scan` | `cloud` | `interview` (immutable after create)
- Discovery fields: `asserted_at`, `asserts`, `asserted_slot`, `asserted_value`, interview review/evidence (`raw_evidence_ref`, `reviewer`, `reviewed_at`, `brief_sha`, `skill_sha`), `supersedes`
- `asserted_by` on `Evidenced` mixin (entity/edge → Discoveries)

### Changed

- `Discovery` description: sourced assertion of a graph fact; entities stay entities
- `Discovery.source` (via slot_usage): required immutable `DiscoverySource` (distinct from `Association.source` endpoints)
- Renamed `evidenced_by` → `asserted_by` on `Evidenced` (breaking)

### Unchanged

- `Finding` (OCSF) — distinct from Discovery
- No instance migration in this release

## 0.1.0

Foundation schema ([DATAP-641](https://dataparade.atlassian.net/browse/DATAP-641)).
