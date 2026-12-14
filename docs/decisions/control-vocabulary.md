# Decision: one shared Control concept and control vocabulary

Ticket: [DATAP-1065](https://dataparade.atlassian.net/browse/DATAP-1065). Used by: internal policy claims ([DATAP-1060](https://dataparade.atlassian.net/browse/DATAP-1060)), the SOC 2 readiness goal and goal slots ([DATAP-1062](https://dataparade.atlassian.net/browse/DATAP-1062)), the Well-Architected security pillar ([DATAP-1063](https://dataparade.atlassian.net/browse/DATAP-1063)), and STRIDE and LINDDUN threat records ([DATAP-1010](https://dataparade.atlassian.net/browse/DATAP-1010), [DATAP-575](https://dataparade.atlassian.net/browse/DATAP-575)). Builds on the `ThreatRecord` mixin of ontology PR #10.

Drafted by an agent. The framework references are proposals that a person has not reviewed yet (`review_status: proposed` in the lookup table).

Decided 2026-12-14: the [NIST Privacy Framework](https://www.nist.gov/privacy-framework) is the reference for the shared control vocabulary. Each control term carries its matching Privacy Framework subcategory ids as a crosswalk, and none where nothing fits. It is vocabulary and crosswalk only, with no severities and no role in ranking.

## Decision

One `Control` class in `schema/control.yaml`, which threats, policies and goals all point at by id.

| Part | Slot | Values |
| --- | --- | --- |
| Id, title, description | `id`, `name`, `description` (core slots) | `name` is the title |
| What it does | `control_kind`, required | `ControlKind`: 27 control terms, for example `encryption_at_rest`, `role_based_access_control`, `access_review`, `change_management`, `incident_response` |
| Family | `control_family`, optional | `ControlFamily`: 13 families, following the Well-Architected security areas and adding the SOC 2 areas the pillar lacks |
| Status | `implementation_status`, required | `ControlImplementationStatus`: `unknown`, `implemented`, `partially_implemented`, `planned`, `not_implemented`, `not_applicable` |
| Interview question | `interview_question` (the slot LINDDUN threats use) | required when the status is `unknown`, and only then |
| Scope | `covers` | graph element ids; absent means the whole system |
| Evidence | `asserted_by`, `finding_refs` (the `Evidenced` mixin), `control_evidence` (the threat records' `ControlEvidence`), `scanner_control_ids` | Facts, Findings and code lines |
| Framework references | `framework_mappings`: `FrameworkMapping` (`framework`, `criterion`, `mapping_relation`) | `ControlFramework`: `nist_privacy_framework_1_1` (the reference crosswalk), `soc2_tsc_2017`, `aws_well_architected_security`, `iso_27001_2022_annex_a`, `nist_csf_2_0` |

Links to controls:

- Threat records: `mitigated_by` on `ThreatRecord`, so STRIDE `Threat` and `LinddunThreat` both get it. It is separate from `control_evidence`, the code lines that set `threat_status`.
- Policies and goals: the `ControlReferencing` mixin with a `controls` slot. No policy or goal class exists yet; DATAP-1060 and DATAP-1062 add the mixin to theirs.
- A policy claim such as "AES-256 at rest" is a Fact that asserts `implementation_status` on a Control (`asserts`, `asserted_slot`). The Control then cites it in `asserted_by`, so a claim can be checked against the code evidence on the same Control.

## Why

- **The vocabulary is the control kind; the Control is the instance.** Three users need the same terms, but each organisation has its own controls with their own status and evidence. A policy, a goal slot and a threat can all point at the same Control.
- **Framework references attach to the control.** One encryption-at-rest control can carry a SOC 2 criterion, a Well-Architected question and an ISO control at once, without picking one framework (knowledge-base wiki, enrichment ladder).
- **Code proves presence, never effectiveness.** `implemented` means the evidence shows the control in place. Whether it operated effectively over a period (SOC 2 Type II) is not modelled.
- **`unknown` comes with a question.** Each gap becomes the next interview question, like the LINDDUN `U`, `Nr` and `Nc` threats. The slot is reused, with a Control-specific description.
- **Ids and short titles only.** The SOC 2 and Well-Architected reference lists (`Soc2CriteriaSeries`, `WellArchitectedSecurityQuestion`) carry ids and titles DataParade wrote. The AICPA and AWS texts are not copied. A rule per framework checks the shape of `criterion`, so free text cannot creep in.
- **The default mappings live in a lookup table.** `taxonomy/mappings/control_kind_frameworks.yaml` maps each kind to its family, SOC 2 criteria and Well-Architected questions, as `app_processing_purposes.yaml` does for purposes. ISO/IEC 27001 and NIST CSF lists can be added under their framework keys. The SOC 2 readiness slot templates (DATAP-1062) can read it to find the kinds that bear on each criterion.
- **Mappings are `related` by default.** A control helps meet a criterion; it rarely satisfies it alone.

## NIST Privacy Framework crosswalk

- **Version 1.1** (NIST CSWP 40). It is the version NIST's Privacy Framework page now presents, and its Core renumbers much of 1.0: for example, 1.0's `PR.AC-P4` is `PR.AA-P5` in 1.1, and `PR.PO-P3` (backups) is `PR.DS-P10`. The value is `nist_privacy_framework_1_1`, so a later version gets its own value instead of silently changing meaning.
- **Subcategory ids only.** The `FrameworkMapping` rule accepts ids like `ID.IM-P1` or `CT.DM-P10`, not category ids (`CT.DM`) or Cybersecurity Framework ids (`PR.DS-01`). Every id in the lookup table was checked against NIST's 1.1 Core spreadsheet: all 23 are live subcategories, and none is one that 1.1 withdrew or moved. A test keeps the withdrawn and moved 1.0 ids out.
- **Empty where nothing fits.** Six kinds have no Privacy Framework subcategory: `key_management`, `data_classification`, `monitoring_and_alerting`, `code_review`, `dependency_scanning` and `input_validation`. A test pins that set, so a mapping can only be added deliberately.
- **No severity or ranking.** The crosswalk is a list of ids per kind. Nothing in it weights, scores or orders controls. Risk ranking stays with [DATAP-916](https://dataparade.atlassian.net/browse/DATAP-916).

## Not done here

- No `Policy`, `PolicyClaim` or goal class, and no SOC 2 readiness slot templates: they belong to DATAP-1060 and DATAP-1062, which can use `ControlReferencing` and the lookup table.
- No ISO/IEC 27001 or NIST CSF entries in the lookup table. The enum values and id rules are in place.
- No control effectiveness or test-of-operation fields.

## Known limitation

`asserted_by` and `finding_refs` cannot hold references in LinkML 1.12 today, on `Control` or on any other `Evidenced` class. `privacy.yaml` redeclares `NamedThing` to add slots, and LinkML replaces the core definition instead of merging it, so `Fact` and `Finding` lose `id` and become inline-only objects. The same issue is why `tests/data/valid/System-in_scope-text.yaml` leaves out `name`. Fixing it touches `core.yaml` and `privacy.yaml` and is left to a separate change.

## Questions for a person

1. Are the SOC 2 and Well-Architected references in the lookup table right? They are criterion-level proposals (for example `encryption_at_rest` → CC6.1, C1.1 and SEC08).
2. Does "Well-Architected" mean the AWS framework? Azure and Google Cloud have frameworks with the same name. Should DATAP-1063 own the `WellArchitectedSecurityQuestion` list?
3. Should an `unknown` control always need an interview question, or only once the interviewer has generated one?
4. Is `name` acceptable as the control's title, or should there be a separate `title` slot?
5. Should `implemented` require evidence, meaning at least one of `asserted_by`, `control_evidence` or `finding_refs`? LinkML rules cannot express "one of these" cleanly, so there is no such rule today.
6. Should the ontology model operating effectiveness (SOC 2 Type II) or evidence freshness on a control, or is that out of scope?
7. Three of the six kinds without a Privacy Framework id have borderline candidates that were left out rather than forced: `data_classification` and `ID.IM-P6` (data elements inventoried), `dependency_scanning` and `PR.DS-P8` (software integrity assessed before use), `input_validation` and `CT.DM-P10` (data processing measures tested). Should any of them be added?
8. There is no control term for data inventory and mapping (`ID.IM-P1` to `ID.IM-P8`) or for privacy policies (`GV.PO-P1`), though DataParade's own graph is an inventory. Should the vocabulary add such terms?
