---
search:
  boost: 5.0
---

# Slot: confidence 


_How sure the scanner is of this edge, from 0 to 1._



<div data-search-exclude markdown="1">



URI: [dp:confidence](https://w3id.org/dataparade/ontology/confidence)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  no  |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Float](Float.md) |
| Domain Of | [Inside](Inside.md), [ScanFact](ScanFact.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Minimum Value | 0 |
| Maximum Value | 1 |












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
description: How sure the scanner is of this edge, from 0 to 1.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Inside
- ScanFact
range: float
minimum_value: 0
maximum_value: 1

```
</details></div>