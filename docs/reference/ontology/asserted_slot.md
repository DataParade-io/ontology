---
search:
  boost: 5.0
---

# Slot: asserted_slot 


_Which attribute on asserts is being set (e.g. actor_kind, data_categories, purpose, in_scope). Omit when the Discovery asserts entity existence only._



<div data-search-exclude markdown="1">



URI: [dp:asserted_slot](https://w3id.org/dataparade/ontology/asserted_slot)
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
| self | dp:asserted_slot |
| native | dp:asserted_slot |




## LinkML Source

<details>
```yaml
name: asserted_slot
description: Which attribute on asserts is being set (e.g. actor_kind, data_categories,
  purpose, in_scope). Omit when the Discovery asserts entity existence only.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Discovery
- Answer
range: string

```
</details></div>