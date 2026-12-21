---
search:
  boost: 5.0
---

# Slot: slot_target 


_What an answer to the slot is about (the kind of element asserts names)._



<div data-search-exclude markdown="1">



URI: [dp:slot_target](https://w3id.org/dataparade/ontology/slot_target)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |  no  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  yes  |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [SlotTarget](SlotTarget.md) |
| Domain Of | [SlotTemplate](SlotTemplate.md), [Question](Question.md) |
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
| self | dp:slot_target |
| native | dp:slot_target |




## LinkML Source

<details>
```yaml
name: slot_target
description: What an answer to the slot is about (the kind of element asserts names).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- SlotTemplate
- Question
range: SlotTarget
required: true

```
</details></div>