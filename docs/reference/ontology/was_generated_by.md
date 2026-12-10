---
search:
  boost: 5.0
---

# Slot: was_generated_by 


_The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, CloudObservation, InterviewSession or ReviewSession (provenance.yaml)._



<div data-search-exclude markdown="1">



URI: [prov:wasGeneratedBy](http://www.w3.org/ns/prov#wasGeneratedBy)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Discovery](Discovery.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [Answer](Answer.md) | A person's answer about a fact, as answers |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Discovery](Discovery.md), [ScanFact](ScanFact.md), [Answer](Answer.md) |
| Slot URI | [prov:wasGeneratedBy](http://www.w3.org/ns/prov#wasGeneratedBy) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:wasGeneratedBy |
| native | dp:was_generated_by |




## LinkML Source

<details>
```yaml
name: was_generated_by
description: 'The activity that produced this entity (prov:wasGeneratedBy): a ScanRun,
  CloudObservation, InterviewSession or ReviewSession (provenance.yaml).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: prov:wasGeneratedBy
domain_of:
- Discovery
- ScanFact
- Answer
range: uriorcurie

```
</details></div>