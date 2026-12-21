---
search:
  boost: 5.0
---

# Slot: identity_key 


_The fact's identity key, stable across scans of the same code._



<div data-search-exclude markdown="1">



URI: [dp:identity_key](https://w3id.org/dataparade/ontology/identity_key)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ScanFact](ScanFact.md), [Answer](Answer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:identity_key |
| native | dp:identity_key |




## LinkML Source

<details>
```yaml
name: identity_key
description: The fact's identity key, stable across scans of the same code.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ScanFact
- Answer
range: string

```
</details></div>