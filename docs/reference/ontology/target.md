---
search:
  boost: 5.0
---

# Slot: target 


_Destination of a reified association._



<div data-search-exclude markdown="1">



URI: [dp:target](https://w3id.org/dataparade/ontology/target)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Association](Association.md) | Reified edge |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  yes  |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  yes  |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [Association](Association.md), [DataFlowFact](DataFlowFact.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:target |
| native | dp:target |




## LinkML Source

<details>
```yaml
name: target
description: Destination of a reified association.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Association
- DataFlowFact
range: NamedThing
required: true

```
</details></div>