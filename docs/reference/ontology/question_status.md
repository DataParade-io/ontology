---
search:
  boost: 5.0
---

# Slot: question_status 


_Open, proposed, answered or dismissed. A derived summary of the question's QuestionEvents, which are the record: when the two disagree, the events win. Stored so a list can be filtered without replaying them._



<div data-search-exclude markdown="1">



URI: [dp:question_status](https://w3id.org/dataparade/ontology/question_status)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Question](Question.md) | One question about the knowledge graph: its text, what it is about, the rule ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [QuestionStatus](QuestionStatus.md) |
| Domain Of | [Question](Question.md) |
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
| self | dp:question_status |
| native | dp:question_status |




## LinkML Source

<details>
```yaml
name: question_status
description: 'Open, proposed, answered or dismissed. A derived summary of the question''s
  QuestionEvents, which are the record: when the two disagree, the events win. Stored
  so a list can be filtered without replaying them.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Question
range: QuestionStatus
required: true

```
</details></div>