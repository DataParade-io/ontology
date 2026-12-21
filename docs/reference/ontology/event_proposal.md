---
search:
  boost: 5.0
---

# Slot: event_proposal 


_The proposal the event is about (proposed, accepted, rejected, withdrawn). questions.json proposal_id._



<div data-search-exclude markdown="1">



URI: [dp:event_proposal](https://w3id.org/dataparade/ontology/event_proposal)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ProposedAnswer](ProposedAnswer.md) |
| Domain Of | [QuestionEvent](QuestionEvent.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:event_proposal |
| native | dp:event_proposal |




## LinkML Source

<details>
```yaml
name: event_proposal
description: The proposal the event is about (proposed, accepted, rejected, withdrawn).
  questions.json proposal_id.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- QuestionEvent
range: ProposedAnswer

```
</details></div>