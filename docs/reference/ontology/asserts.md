---
search:
  boost: 5.0
---

# Slot: asserts 


_URI of the graph entity or association instance this Discovery asserts (e.g. Actor, System, SendsDataTo edge object)._



<div data-search-exclude markdown="1">



URI: [dp:asserts](https://w3id.org/dataparade/ontology/asserts)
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
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Discovery](Discovery.md), [Answer](Answer.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:asserts |
| native | dp:asserts |




## LinkML Source

<details>
```yaml
name: asserts
description: URI of the graph entity or association instance this Discovery asserts
  (e.g. Actor, System, SendsDataTo edge object).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Discovery
- Answer
range: uriorcurie
required: true

```
</details></div>