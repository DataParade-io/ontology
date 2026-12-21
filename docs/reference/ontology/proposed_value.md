---
search:
  boost: 5.0
---

# Slot: proposed_value 


_The value the agent proposes for the question's asserted_slot, in the shape of asserted_value on a Fact (an enum token, a JSON-encoded list, or text). questions.json keeps it as JSON (value); the app as jsonb (proposed_value). For a list property, the items to add._



<div data-search-exclude markdown="1">



URI: [dp:proposed_value](https://w3id.org/dataparade/ontology/proposed_value)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |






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
| self | dp:proposed_value |
| native | dp:proposed_value |




## LinkML Source

<details>
```yaml
name: proposed_value
description: The value the agent proposes for the question's asserted_slot, in the
  shape of asserted_value on a Fact (an enum token, a JSON-encoded list, or text).
  questions.json keeps it as JSON (value); the app as jsonb (proposed_value). For
  a list property, the items to add.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- ProposedAnswer
range: string

```
</details></div>