---
search:
  boost: 5.0
---

# Slot: proposal_status 


_Pending, accepted, rejected or withdrawn. A derived summary of the proposal's QuestionEvents, which are the record: when the two disagree, the events win. An agent can withdraw its own pending proposal._



<div data-search-exclude markdown="1">



URI: [dp:proposal_status](https://w3id.org/dataparade/ontology/proposal_status)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ProposalStatus](ProposalStatus.md) |
| Domain Of | [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:proposal_status |
| native | dp:proposal_status |




## LinkML Source

<details>
```yaml
name: proposal_status
description: 'Pending, accepted, rejected or withdrawn. A derived summary of the proposal''s
  QuestionEvents, which are the record: when the two disagree, the events win. An
  agent can withdraw its own pending proposal.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ProposedAnswer
range: ProposalStatus

```
</details></div>