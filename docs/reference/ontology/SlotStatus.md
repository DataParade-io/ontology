---
search:
  boost: 2.0
---


# Enum: SlotStatus 




_Status of one slot of an interview goal on one element._



<div data-search-exclude markdown="1">

URI: [dp:SlotStatus](https://w3id.org/dataparade/ontology/SlotStatus)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| unknown | None | Nobody has given the value yet: no scan, agent, interview or review Fact |
| answered | None | Facts give the value |
| not_applicable | None | The slot does not apply to this element, for example an Art |




## Slots

| Name | Description |
| ---  | --- |
| [slot_status](slot_status.md) | Whether the slot is unknown, answered, or not applicable |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: SlotStatus
description: Status of one slot of an interview goal on one element.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  unknown:
    text: unknown
    description: 'Nobody has given the value yet: no scan, agent, interview or review
      Fact. An interview question settles it.'
  answered:
    text: answered
    description: Facts give the value. Never answered without them.
  not_applicable:
    text: not_applicable
    description: The slot does not apply to this element, for example an Art. 9 condition
      on a flow that carries no special category data, or a transfer mechanism on
      a flow that stays in the EEA.

```
</details>

</div>