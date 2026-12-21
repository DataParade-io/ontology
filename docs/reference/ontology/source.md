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
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  yes  |
| [ThreatRecord](ThreatRecord.md) | The pattern STRIDE and LINDDUN threat records share: applies_to, element_shap... |  yes  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  yes  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  yes  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  yes  |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  yes  |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  yes  |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  yes  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [Association](Association.md), [Fact](Fact.md), [ThreatRecord](ThreatRecord.md), [DataFlowFact](DataFlowFact.md), [PillarAssessment](PillarAssessment.md) |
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
- Fact
- ThreatRecord
- DataFlowFact
- PillarAssessment
range: NamedThing
required: true

```
</details></div>