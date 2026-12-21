---
search:
  boost: 5.0
---

# Slot: question_key 


_The dedup key of the question: element key plus slot, one question per key. The id is derived from it (q_ and 12 hex digits of its SHA-256 in questions.json). Stable: rescans and re-ranking keep it._



<div data-search-exclude markdown="1">



URI: [dp:question_key](https://w3id.org/dataparade/ontology/question_key)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:question_key |
| native | dp:question_key |




## LinkML Source

<details>
```yaml
name: question_key
description: 'The dedup key of the question: element key plus slot, one question per
  key. The id is derived from it (q_ and 12 hex digits of its SHA-256 in questions.json).
  Stable: rescans and re-ranking keep it.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Question
range: string

```
</details></div>