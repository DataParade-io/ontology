---
search:
  boost: 5.0
---

# Slot: mitigated_by 


_The controls that mitigate this threat, by id. Separate from control_evidence, the code lines that set threat_status: a mitigated threat usually cites both._



<div data-search-exclude markdown="1">



URI: [dp:mitigated_by](https://w3id.org/dataparade/ontology/mitigated_by)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Control](Control.md) |
| Domain Of | [ThreatRecord](ThreatRecord.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:mitigated_by |
| native | dp:mitigated_by |




## LinkML Source

<details>
```yaml
name: mitigated_by
description: 'The controls that mitigate this threat, by id. Separate from control_evidence,
  the code lines that set threat_status: a mitigated threat usually cites both.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ThreatRecord
range: Control
multivalued: true

```
</details></div>