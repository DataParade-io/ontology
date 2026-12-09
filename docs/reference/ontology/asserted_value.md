---
search:
  boost: 5.0
---

# Slot: asserted_value 


_Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum list, or approved text per slot rules)._



<div data-search-exclude markdown="1">



URI: [dp:asserted_value](https://w3id.org/dataparade/ontology/asserted_value)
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
| self | dp:asserted_value |
| native | dp:asserted_value |




## LinkML Source

<details>
```yaml
name: asserted_value
description: Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum
  list, or approved text per slot rules).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Discovery
- Answer
range: string

```
</details></div>