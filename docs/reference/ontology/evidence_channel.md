---
search:
  boost: 5.0
---

# Slot: evidence_channel 

<div data-search-exclude markdown="1">



URI: [dp:evidence_channel](https://w3id.org/dataparade/ontology/evidence_channel)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SourceRegion](SourceRegion.md) | A line range of one file in a source revision |  no  |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [EvidenceChannel](EvidenceChannel.md) |
| Domain Of | [SourceRegion](SourceRegion.md), [ScanFact](ScanFact.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:evidence_channel |
| native | dp:evidence_channel |




## LinkML Source

<details>
```yaml
name: evidence_channel
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- SourceRegion
- ScanFact
range: EvidenceChannel

```
</details></div>