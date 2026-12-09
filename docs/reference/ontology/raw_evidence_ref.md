---
search:
  boost: 5.0
---

# Slot: raw_evidence_ref 


_Pointer to unedited transcript, notes, or API dump. Required for interview-sourced Discoveries that land in living KB; recommended for scan/cloud. Not mapper-only JSON._



<div data-search-exclude markdown="1">



URI: [dp:raw_evidence_ref](https://w3id.org/dataparade/ontology/raw_evidence_ref)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Discovery](Discovery.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Answer](Answer.md) | A person's answer about a fact, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Discovery](Discovery.md), [Answer](Answer.md) |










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
description: Pointer to unedited transcript, notes, or API dump. Required for interview-sourced
  Discoveries that land in living KB; recommended for scan/cloud. Not mapper-only
  JSON.
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- prov:hadPrimarySource
rank: 1000
domain_of:
- Discovery
- Answer
range: string

```
</details></div>