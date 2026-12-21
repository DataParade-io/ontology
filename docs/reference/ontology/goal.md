---
search:
  boost: 5.0
---

# Slot: goal 


_The interview goal id, for example well_architected._



<div data-search-exclude markdown="1">



URI: [dp:goal](https://w3id.org/dataparade/ontology/goal)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [WellArchitectedSlotTemplates](WellArchitectedSlotTemplates.md) | The practices and slot templates of the Well-Architected goal, as one documen... |  yes  |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [WellArchitectedSlotTemplates](WellArchitectedSlotTemplates.md), [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:goal |
| native | dp:goal |




## LinkML Source

<details>
```yaml
name: goal
description: The interview goal id, for example well_architected.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- WellArchitectedSlotTemplates
- Question
range: string

```
</details></div>