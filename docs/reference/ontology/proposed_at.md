---
search:
  boost: 5.0
---

# Slot: proposed_at 


_When the proposal was filed._



<div data-search-exclude markdown="1">



URI: [dp:proposed_at](https://w3id.org/dataparade/ontology/proposed_at)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | One agent's proposal of a value for a Question, with the reason and the code ... |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Datetime](Datetime.md) |
| Domain Of | [ProposedAnswer](ProposedAnswer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:proposed_at |
| native | dp:proposed_at |
| exact | prov:generatedAtTime |




## LinkML Source

<details>
```yaml
name: proposed_at
description: When the proposal was filed.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:generatedAtTime
rank: 1000
domain_of:
- ProposedAnswer
range: datetime

```
</details></div>