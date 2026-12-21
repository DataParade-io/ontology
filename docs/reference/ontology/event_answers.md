---
search:
  boost: 5.0
---

# Slot: event_answers 


_The Answers an answered event names (questions.json answer_ids)._



<div data-search-exclude markdown="1">



URI: [dp:event_answers](https://w3id.org/dataparade/ontology/event_answers)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Answer](Answer.md) |
| Domain Of | [QuestionEvent](QuestionEvent.md) |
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
| self | dp:event_answers |
| native | dp:event_answers |




## LinkML Source

<details>
```yaml
name: event_answers
description: The Answers an answered event names (questions.json answer_ids).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- QuestionEvent
range: Answer
multivalued: true

```
</details></div>