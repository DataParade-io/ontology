---
search:
  boost: 5.0
---

# Slot: question_kind 


_The kind of question: general_context, element_property, flow_categories, threat or other. questions.json does not store it; it follows from the rule that raised the question._



<div data-search-exclude markdown="1">



URI: [dp:question_kind](https://w3id.org/dataparade/ontology/question_kind)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [QuestionKind](QuestionKind.md) |
| Domain Of | [Question](Question.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:question_kind |
| native | dp:question_kind |




## LinkML Source

<details>
```yaml
name: question_kind
description: 'The kind of question: general_context, element_property, flow_categories,
  threat or other. questions.json does not store it; it follows from the rule that
  raised the question.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Question
range: QuestionKind

```
</details></div>