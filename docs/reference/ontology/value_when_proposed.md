---
search:
  boost: 5.0
---

# Slot: value_when_proposed 


_The value of the slot when the agent proposed, so accepting can warn that it has changed since. The app's current_value. Absent when the slot had no value. questions.json does not store it._



<div data-search-exclude markdown="1">



URI: [dp:value_when_proposed](https://w3id.org/dataparade/ontology/value_when_proposed)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:value_when_proposed |
| native | dp:value_when_proposed |




## LinkML Source

<details>
```yaml
name: value_when_proposed
description: The value of the slot when the agent proposed, so accepting can warn
  that it has changed since. The app's current_value. Absent when the slot had no
  value. questions.json does not store it.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ProposedAnswer
range: string

```
</details></div>