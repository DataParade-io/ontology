---
search:
  boost: 5.0
---

# Slot: created_at 


_When the question first appeared. The time of its created event._



<div data-search-exclude markdown="1">



URI: [dp:created_at](https://w3id.org/dataparade/ontology/created_at)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Datetime](Datetime.md) |
| Domain Of | [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:created_at |
| native | dp:created_at |
| exact | prov:generatedAtTime |




## LinkML Source

<details>
```yaml
name: created_at
description: When the question first appeared. The time of its created event.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:generatedAtTime
rank: 1000
domain_of:
- Question
range: datetime

```
</details></div>