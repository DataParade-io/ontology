---
search:
  boost: 2.0
---


# Enum: ControlFramework 




_A framework a control maps to. FrameworkMapping.criterion holds the framework's own identifier, in the form given for each value._



<div data-search-exclude markdown="1">

URI: [dp:ControlFramework](https://w3id.org/dataparade/ontology/ControlFramework)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| soc2_tsc_2017 | None | Criteria ids such as CC6 | Title: AICPA SOC 2 Trust Services Criteria (2017, points of focus revised 2022)<br>|
| aws_well_architected_security | None | Question ids SEC01 to SEC11 (WellArchitectedSecurityQuestion), or a best prac... | Title: AWS Well-Architected Framework, security pillar<br>|
| iso_27001_2022_annex_a | None | Annex A control ids from A | Title: ISO/IEC 27001:2022 Annex A<br>|
| nist_csf_2_0 | None | Function, category or subcategory ids such as PR, PR | Title: NIST Cybersecurity Framework 2.0<br>|
| nist_privacy_framework_1_1 | None | The reference crosswalk for the control vocabulary (decided 2026-12-14, DATAP... | Title: NIST Privacy Framework 1.1<br>|




## Slots

| Name | Description |
| ---  | --- |
| [framework](framework.md) | The external framework of the criterion |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ControlFramework
description: A framework a control maps to. FrameworkMapping.criterion holds the framework's
  own identifier, in the form given for each value.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  soc2_tsc_2017:
    text: soc2_tsc_2017
    description: Criteria ids such as CC6.1, A1.2, C1.1, PI1.2 or P4.2, or a series
      id such as CC6 (Soc2CriteriaSeries). The common criteria CC1 to CC9 cover the
      Security category; A1, C1, PI1 and P1 to P8 are the Availability, Confidentiality,
      Processing Integrity and Privacy categories.
    title: AICPA SOC 2 Trust Services Criteria (2017, points of focus revised 2022)
  aws_well_architected_security:
    text: aws_well_architected_security
    description: Question ids SEC01 to SEC11 (WellArchitectedSecurityQuestion), or
      a best practice id such as SEC08-BP02.
    title: AWS Well-Architected Framework, security pillar
  iso_27001_2022_annex_a:
    text: iso_27001_2022_annex_a
    description: Annex A control ids from A.5.1 to A.8.34, such as A.8.24. Room for
      mappings; DataParade does not map control kinds to it yet.
    title: ISO/IEC 27001:2022 Annex A
  nist_csf_2_0:
    text: nist_csf_2_0
    description: Function, category or subcategory ids such as PR, PR.DS or PR.DS-01.
      Room for mappings; DataParade does not map control kinds to it yet.
    title: NIST Cybersecurity Framework 2.0
  nist_privacy_framework_1_1:
    text: nist_privacy_framework_1_1
    description: 'The reference crosswalk for the control vocabulary (decided 2026-12-14,
      DATAP-1065). Subcategory ids of the Privacy Framework 1.1 Core (NIST CSWP 40),
      such as ID.IM-P1, GV.PO-P1, CT.DM-P1 or PR.DS-P1. Use 1.1 ids, not the 1.0 ids
      that 1.1 withdrew or moved (for example PR.AC-P4 is PR.AA-P5 in 1.1). A crosswalk
      only: it carries no severity and plays no part in ranking.'
    title: NIST Privacy Framework 1.1

```
</details>

</div>