---
search:
  boost: 5.0
---

# Slot: asserted_slot 


_Which attribute on asserts is being set (e.g. actor_kind, data_categories, purpose, in_scope). Omit when the Fact asserts entity existence only._



<div data-search-exclude markdown="1">



URI: [dp:asserted_slot](https://w3id.org/dataparade/ontology/asserted_slot)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  yes  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Fact](Fact.md), [Question](Question.md) |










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
  purpose, in_scope). Omit when the Fact asserts entity existence only.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Fact
- Question
range: string

```
</details></div>