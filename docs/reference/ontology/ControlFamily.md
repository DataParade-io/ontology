---
search:
  boost: 2.0
---


# Enum: ControlFamily 




_The family of a control. One value per control._



<div data-search-exclude markdown="1">

URI: [dp:ControlFamily](https://w3id.org/dataparade/ontology/ControlFamily)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| governance_and_risk | None | Security ownership, policies, risk assessment and the oversight that keeps th... | Title: Governance and risk<br>|
| identity_and_access | None | Who and what can sign in, and what each identity may do: authentication, role... | Title: Identity and access<br>|
| detection_and_monitoring | None | Logs, audit trails, monitoring and alerts that show security events | Title: Detection and monitoring<br>|
| infrastructure_protection | None | Network and compute protection: segmentation, separate environments, patching... | Title: Infrastructure protection<br>|
| data_protection | None | Classification, encryption at rest and in transit, key management, retention ... | Title: Data protection<br>|
| incident_response | None | Preparing for, handling and learning from security incidents | Title: Incident response<br>|
| application_security | None | Secure development: code review, dependency and code scanning, input handling | Title: Application security<br>|
| change_management | None | How changes to code and infrastructure are proposed, approved, tested and dep... | Title: Change management<br>|
| vendor_management | None | Choosing and reviewing third parties and sub-processors | Title: Vendor management<br>|
| personnel_security | None | People-side controls: security awareness training, onboarding and offboarding | Title: Personnel security<br>|
| availability_and_resilience | None | Backups, restore tests, capacity and recovery plans | Title: Availability and resilience<br>|
| processing_integrity | None | Processing that is complete, valid, accurate and timely | Title: Processing integrity<br>|
| privacy | None | Notice, choice and consent, use and retention, access and disclosure of perso... | Title: Privacy<br>|




## Slots

| Name | Description |
| ---  | --- |
| [control_family](control_family.md) | The family of the control |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ControlFamily
description: The family of a control. One value per control.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  governance_and_risk:
    text: governance_and_risk
    description: Security ownership, policies, risk assessment and the oversight that
      keeps the other controls working. Well-Architected security foundations (SEC01);
      SOC 2 CC1 to CC5.
    title: Governance and risk
  identity_and_access:
    text: identity_and_access
    description: 'Who and what can sign in, and what each identity may do: authentication,
      roles, least privilege, access reviews, secrets. Well-Architected SEC02 and
      SEC03; SOC 2 CC6.'
    title: Identity and access
  detection_and_monitoring:
    text: detection_and_monitoring
    description: Logs, audit trails, monitoring and alerts that show security events.
      Well-Architected SEC04; SOC 2 CC7.
    title: Detection and monitoring
  infrastructure_protection:
    text: infrastructure_protection
    description: 'Network and compute protection: segmentation, separate environments,
      patching and vulnerability management. Well-Architected SEC05 and SEC06; SOC
      2 CC6 and CC7.'
    title: Infrastructure protection
  data_protection:
    text: data_protection
    description: Classification, encryption at rest and in transit, key management,
      retention and disposal. Well-Architected SEC07 to SEC09; SOC 2 CC6 and C1.
    title: Data protection
  incident_response:
    text: incident_response
    description: Preparing for, handling and learning from security incidents. Well-Architected
      SEC10; SOC 2 CC7.
    title: Incident response
  application_security:
    text: application_security
    description: 'Secure development: code review, dependency and code scanning, input
      handling. Well-Architected SEC11; SOC 2 CC8.'
    title: Application security
  change_management:
    text: change_management
    description: How changes to code and infrastructure are proposed, approved, tested
      and deployed. SOC 2 CC8.
    title: Change management
  vendor_management:
    text: vendor_management
    description: Choosing and reviewing third parties and sub-processors. SOC 2 CC9.
    title: Vendor management
  personnel_security:
    text: personnel_security
    description: 'People-side controls: security awareness training, onboarding and
      offboarding. SOC 2 CC1 and CC2.'
    title: Personnel security
  availability_and_resilience:
    text: availability_and_resilience
    description: Backups, restore tests, capacity and recovery plans. SOC 2 Availability
      (A1). The Well-Architected reliability pillar, not the security pillar, covers
      most of it.
    title: Availability and resilience
  processing_integrity:
    text: processing_integrity
    description: Processing that is complete, valid, accurate and timely. SOC 2 Processing
      Integrity (PI1).
    title: Processing integrity
  privacy:
    text: privacy
    description: Notice, choice and consent, use and retention, access and disclosure
      of personal information. SOC 2 Privacy (P1 to P8).
    title: Privacy

```
</details>

</div>