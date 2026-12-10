---
search:
  boost: 5.0
---

# Slot: fact_id 

<div data-search-exclude markdown="1">



URI: [dp:fact_id](https://w3id.org/dataparade/ontology/fact_id)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ScanFact](ScanFact.md) | A node or edge the scanner found |  no  |
| [ComponentFact](ComponentFact.md) | A component (asset, actor or third party) the scanner found |  no  |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ScanFact](ScanFact.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:fact_id |
| native | dp:fact_id |




## LinkML Source

<details>
```yaml
name: fact_id
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ScanFact
range: string

```
</details></div>