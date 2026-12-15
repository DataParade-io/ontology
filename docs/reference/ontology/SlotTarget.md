---
search:
  boost: 2.0
---


# Enum: SlotTarget 




_The kind of graph element an answer to a slot is about: the Fact's asserts. The values follow the interview brief's slot targets in dataparade-cli._



<div data-search-exclude markdown="1">

URI: [dp:SlotTarget](https://w3id.org/dataparade/ontology/SlotTarget)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| system | None | The whole system in scope (asserts is the system, dp:a0/system in the CLI) |
| actor | None | One actor |
| component | None | One component, such as a service or a data store |
| flow | None | One data flow |




## Slots

| Name | Description |
| ---  | --- |
| [slot_target](slot_target.md) | What an answer to the slot is about (the kind of element asserts names) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: SlotTarget
description: 'The kind of graph element an answer to a slot is about: the Fact''s
  asserts. The values follow the interview brief''s slot targets in dataparade-cli.'
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  system:
    text: system
    description: The whole system in scope (asserts is the system, dp:a0/system in
      the CLI).
  actor:
    text: actor
    description: One actor.
  component:
    text: component
    description: One component, such as a service or a data store.
  flow:
    text: flow
    description: One data flow.

```
</details>

</div>