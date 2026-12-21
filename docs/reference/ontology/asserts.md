---
search:
  boost: 5.0
---

# Slot: asserts 


_URI of the graph entity or association instance this Fact asserts (e.g. Actor, System, SendsDataTo edge object)._



<div data-search-exclude markdown="1">



URI: [dp:asserts](https://w3id.org/dataparade/ontology/asserts)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [DpiaSlot](DpiaSlot.md) | The status of one DPIA slot (dpia_slot) on one element (asserts): unknown, wi... |  yes  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  yes  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  yes  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Fact](Fact.md), [DpiaSlot](DpiaSlot.md), [PillarAssessment](PillarAssessment.md), [Question](Question.md), [ProposedAnswer](ProposedAnswer.md) |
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
| self | dp:asserts |
| native | dp:asserts |




## LinkML Source

<details>
```yaml
name: asserts
description: URI of the graph entity or association instance this Fact asserts (e.g.
  Actor, System, SendsDataTo edge object).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Fact
- DpiaSlot
- PillarAssessment
- Question
- ProposedAnswer
range: uriorcurie
required: true

```
</details></div>