---
search:
  boost: 5.0
---

# Slot: event_actor 


_Who did it: the PersonAgent for a decision (accepted, rejected, answered, dismissed), the SoftwareAgent for proposed. Absent for created and reopened, which the system does. questions.json actor, a string._



<div data-search-exclude markdown="1">



URI: [dp:event_actor](https://w3id.org/dataparade/ontology/event_actor)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [QuestionEvent](QuestionEvent.md) | One step in the life of a question or of one of its proposals: created, propo... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [QuestionEvent](QuestionEvent.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:event_actor |
| native | dp:event_actor |
| broad | prov:wasAssociatedWith |




## LinkML Source

<details>
```yaml
name: event_actor
description: 'Who did it: the PersonAgent for a decision (accepted, rejected, answered,
  dismissed), the SoftwareAgent for proposed. Absent for created and reopened, which
  the system does. questions.json actor, a string.'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:wasAssociatedWith
rank: 1000
domain_of:
- QuestionEvent
range: uriorcurie

```
</details></div>