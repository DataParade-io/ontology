---
search:
  boost: 5.0
---

# Slot: has_data 


_W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory vocabulary._



<div data-search-exclude markdown="1">



URI: [dpv:hasData](https://w3id.org/dpv#hasData)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DataFlowFact](DataFlowFact.md) | A data flow between two components |  no  |
| [DataItemFact](DataItemFact.md) | A kind of data the scanner found in code, named by a W3C DPV concept, derived... |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [DataFlowFact](DataFlowFact.md), [DataItemFact](DataItemFact.md), [Answer](Answer.md) |
| Slot URI | [dpv:hasData](https://w3id.org/dpv#hasData) |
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
| self | dpv:hasData |
| native | dp:has_data |




## LinkML Source

<details>
```yaml
name: has_data
description: W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory
  vocabulary.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
slot_uri: dpv:hasData
domain_of:
- DataFlowFact
- DataItemFact
- Answer
range: uriorcurie
multivalued: true

```
</details></div>