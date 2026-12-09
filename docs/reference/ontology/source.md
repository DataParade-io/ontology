---
search:
  boost: 5.0
---

# Slot: source 


_Origin of a reified association (Association.source / target endpoints)._



<div data-search-exclude markdown="1">



URI: [dp:source](https://w3id.org/dataparade/ontology/source)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Association](Association.md) | Reified edge |  no  |
| [Discovery](Discovery.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  yes  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  yes  |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  yes  |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [Association](Association.md), [Discovery](Discovery.md), [DataFlowFact](DataFlowFact.md) |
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
| self | dp:source |
| native | dp:source |




## LinkML Source

<details>
```yaml
name: source
description: Origin of a reified association (Association.source / target endpoints).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Association
- Discovery
- DataFlowFact
range: NamedThing
required: true

```
</details></div>