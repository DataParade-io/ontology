---
search:
  boost: 5.0
---

# Slot: was_derived_from 


_The entities this one was derived from, such as the source regions that are a fact's evidence._



<div data-search-exclude markdown="1">



URI: [prov:wasDerivedFrom](http://www.w3.org/ns/prov#wasDerivedFrom)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  yes  |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ProvenanceEntity](ProvenanceEntity.md) |
| Domain Of | [ScanFact](ScanFact.md), [PillarAssessment](PillarAssessment.md), [ProposedAnswer](ProposedAnswer.md) |
| Slot URI | [prov:wasDerivedFrom](http://www.w3.org/ns/prov#wasDerivedFrom) |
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
| self | prov:wasDerivedFrom |
| native | dp:was_derived_from |




## LinkML Source

<details>
```yaml
name: was_derived_from
description: The entities this one was derived from, such as the source regions that
  are a fact's evidence.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:wasDerivedFrom
domain_of:
- ScanFact
- PillarAssessment
- ProposedAnswer
range: ProvenanceEntity
multivalued: true

```
</details></div>