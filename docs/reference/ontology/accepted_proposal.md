---
search:
  boost: 5.0
---

# Slot: accepted_proposal 


_The proposal a person accepted to give this answer. Absent when a person answered directly. The answer's asserted_value is the final value: the proposal's proposed_value, or the person's edit of it (edited_from_proposal)._



<div data-search-exclude markdown="1">



URI: [dp:accepted_proposal](https://w3id.org/dataparade/ontology/accepted_proposal)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ProposedAnswer](ProposedAnswer.md) |
| Domain Of | [Answer](Answer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:accepted_proposal |
| native | dp:accepted_proposal |
| related | prov:wasDerivedFrom |




## LinkML Source

<details>
```yaml
name: accepted_proposal
description: 'The proposal a person accepted to give this answer. Absent when a person
  answered directly. The answer''s asserted_value is the final value: the proposal''s
  proposed_value, or the person''s edit of it (edited_from_proposal).'
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- prov:wasDerivedFrom
rank: 1000
domain_of:
- Answer
range: ProposedAnswer

```
</details></div>