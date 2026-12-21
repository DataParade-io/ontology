---
search:
  boost: 5.0
---

# Slot: slot_name 


_The token answers use as asserted_slot, in snake case. A slot the goal adds takes the goal's prefix, for example wa_rel_recovery_time_objective; a slot that asks for an existing shared ontology slot keeps that slot's name, for example purpose, so its answers land on the same slot as answers from other goals. Stable: renaming it orphans landed answers._



<div data-search-exclude markdown="1">



URI: [dp:slot_name](https://w3id.org/dataparade/ontology/slot_name)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |  no  |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [SlotTemplate](SlotTemplate.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Identifier | Yes |


### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^[a-z][a-z0-9_]*$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:slot_name |
| native | dp:slot_name |




## LinkML Source

<details>
```yaml
name: slot_name
description: 'The token answers use as asserted_slot, in snake case. A slot the goal
  adds takes the goal''s prefix, for example wa_rel_recovery_time_objective; a slot
  that asks for an existing shared ontology slot keeps that slot''s name, for example
  purpose, so its answers land on the same slot as answers from other goals. Stable:
  renaming it orphans landed answers.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
identifier: true
domain_of:
- SlotTemplate
range: string
required: true
pattern: ^[a-z][a-z0-9_]*$

```
</details></div>