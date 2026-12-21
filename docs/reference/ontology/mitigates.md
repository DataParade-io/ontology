---
search:
  boost: 5.0
---

# Slot: mitigates 


_The ids of the threat records (LINDDUN or STRIDE) this measure mitigates. Ids for the reason given on risks._



<div data-search-exclude markdown="1">



URI: [dp:mitigates](https://w3id.org/dataparade/ontology/mitigates)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Mitigation](Mitigation.md) | One measure that addresses DPIA risks (Art |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Mitigation](Mitigation.md) |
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
| self | dp:mitigates |
| native | dp:mitigates |
| related | dpv:mitigatesRisk |




## LinkML Source

<details>
```yaml
name: mitigates
description: The ids of the threat records (LINDDUN or STRIDE) this measure mitigates.
  Ids for the reason given on risks.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- dpv:mitigatesRisk
rank: 1000
domain_of:
- Mitigation
range: uriorcurie
multivalued: true

```
</details></div>