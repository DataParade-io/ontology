---
search:
  boost: 5.0
---

# Slot: edited_from_proposal 


_True when the person changed the value while accepting: asserted_value of this Answer differs from the proposed_value of accepted_proposal. Then the Answer is the person's own: source review, the person in was_attributed_to and reviewer. False or absent when the accepted value is the proposed one: source agent. Only on an Answer with accepted_proposal. The final value is always the Answer's own asserted_value; the proposal keeps the agent's original proposed_value, so both are retained. Write it only when true and leave it out otherwise: the schema treats a present value as an edit (LinkML rules cannot test for the boolean value itself)._



<div data-search-exclude markdown="1">



URI: [dp:edited_from_proposal](https://w3id.org/dataparade/ontology/edited_from_proposal)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Boolean](Boolean.md) |
| Domain Of | [Answer](Answer.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:edited_from_proposal |
| native | dp:edited_from_proposal |




## LinkML Source

<details>
```yaml
name: edited_from_proposal
description: 'True when the person changed the value while accepting: asserted_value
  of this Answer differs from the proposed_value of accepted_proposal. Then the Answer
  is the person''s own: source review, the person in was_attributed_to and reviewer.
  False or absent when the accepted value is the proposed one: source agent. Only
  on an Answer with accepted_proposal. The final value is always the Answer''s own
  asserted_value; the proposal keeps the agent''s original proposed_value, so both
  are retained. Write it only when true and leave it out otherwise: the schema treats
  a present value as an edit (LinkML rules cannot test for the boolean value itself).'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Answer
range: boolean

```
</details></div>