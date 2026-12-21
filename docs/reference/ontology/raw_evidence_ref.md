---
search:
  boost: 5.0
---

# Slot: raw_evidence_ref 


_Pointer to unedited transcript, notes, API dump, or the agent's cited code locations. Required for interview-sourced Facts that land in living KB; recommended for scan, cloud and agent. Not mapper-only JSON._



<div data-search-exclude markdown="1">



URI: [dp:raw_evidence_ref](https://w3id.org/dataparade/ontology/raw_evidence_ref)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Answer](Answer.md) | An answer about a fact, as answers |  no  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Fact](Fact.md), [Answer](Answer.md), [PillarAssessment](PillarAssessment.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:raw_evidence_ref |
| native | dp:raw_evidence_ref |
| related | prov:hadPrimarySource |




## LinkML Source

<details>
```yaml
name: raw_evidence_ref
description: Pointer to unedited transcript, notes, API dump, or the agent's cited
  code locations. Required for interview-sourced Facts that land in living KB; recommended
  for scan, cloud and agent. Not mapper-only JSON.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- prov:hadPrimarySource
rank: 1000
domain_of:
- Fact
- Answer
- PillarAssessment
range: string

```
</details></div>