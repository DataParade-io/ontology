---
search:
  boost: 5.0
---

# Slot: confidence 

<div data-search-exclude markdown="1">



URI: [dp:confidence](https://w3id.org/dataparade/ontology/confidence)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [ScanFact](ScanFact.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:confidence |
| native | dp:confidence |




## LinkML Source

<details>
```yaml
name: confidence
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ScanFact
range: float

```
</details></div>