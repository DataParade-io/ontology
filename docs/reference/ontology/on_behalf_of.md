---
search:
  boost: 5.0
---

# Slot: on_behalf_of 


_The PersonAgent the agent acted for: the signed-in user of the MCP session. The app's proposed_by_user_id. Absent for an API key. Not the reviewer: the person who proposes through an agent may also review, and the review is recorded apart._



<div data-search-exclude markdown="1">



URI: [dp:on_behalf_of](https://w3id.org/dataparade/ontology/on_behalf_of)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:on_behalf_of |
| native | dp:on_behalf_of |
| related | prov:actedOnBehalfOf |




## LinkML Source

<details>
```yaml
name: on_behalf_of
description: 'The PersonAgent the agent acted for: the signed-in user of the MCP session.
  The app''s proposed_by_user_id. Absent for an API key. Not the reviewer: the person
  who proposes through an agent may also review, and the review is recorded apart.'
from_schema: https://w3id.org/dataparade/ontology
related_mappings:
- prov:actedOnBehalfOf
rank: 1000
domain_of:
- ProposedAnswer
range: uriorcurie

```
</details></div>