---
search:
  boost: 5.0
---

# Slot: answer_targets 


_Every element an answer to the question lands on, one Answer per element (questions.json targets). The same ids as asserts of those Answers. Often one element; a question merged across elements by the dedup key has several._



<div data-search-exclude markdown="1">



URI: [dp:answer_targets](https://w3id.org/dataparade/ontology/answer_targets)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Question](Question.md) |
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
| self | dp:answer_targets |
| native | dp:answer_targets |




## LinkML Source

<details>
```yaml
name: answer_targets
description: Every element an answer to the question lands on, one Answer per element
  (questions.json targets). The same ids as asserts of those Answers. Often one element;
  a question merged across elements by the dedup key has several.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Question
range: uriorcurie
multivalued: true

```
</details></div>