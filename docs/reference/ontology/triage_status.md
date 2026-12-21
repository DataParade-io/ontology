---
search:
  boost: 5.0
---

# Slot: triage_status 


_Where the threat is in triage: proposed until a person confirms it, accepts the risk, or marks it not applicable or a false positive. Shared by STRIDE and LINDDUN threats; separate from threat_status, which rules and evidence set._



<div data-search-exclude markdown="1">



URI: [dp:triage_status](https://w3id.org/dataparade/ontology/triage_status)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ThreatTriageStatus](ThreatTriageStatus.md) |
| Domain Of | [ThreatRecord](ThreatRecord.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:triage_status |
| native | dp:triage_status |




## LinkML Source

<details>
```yaml
name: triage_status
description: 'Where the threat is in triage: proposed until a person confirms it,
  accepts the risk, or marks it not applicable or a false positive. Shared by STRIDE
  and LINDDUN threats; separate from threat_status, which rules and evidence set.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ThreatRecord
range: ThreatTriageStatus

```
</details></div>