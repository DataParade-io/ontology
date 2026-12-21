---
search:
  boost: 5.0
---

# Slot: threat_status 


_The status the rules gave this threat: unknown, or mitigated or open when evidence set it. Shared by STRIDE and LINDDUN threats._



<div data-search-exclude markdown="1">



URI: [dp:threat_status](https://w3id.org/dataparade/ontology/threat_status)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  yes  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ThreatStatus](ThreatStatus.md) |
| Domain Of | [ThreatRecord](ThreatRecord.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:threat_status |
| native | dp:threat_status |




## LinkML Source

<details>
```yaml
name: threat_status
description: 'The status the rules gave this threat: unknown, or mitigated or open
  when evidence set it. Shared by STRIDE and LINDDUN threats.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ThreatRecord
range: ThreatStatus

```
</details></div>