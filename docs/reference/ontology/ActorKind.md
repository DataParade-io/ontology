---
search:
  boost: 2.0
---


# Enum: ActorKind 




_How an Actor should be interpreted on C4 context/landscape views._



<div data-search-exclude markdown="1">

URI: [dp:ActorKind](https://w3id.org/dataparade/ontology/ActorKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| person | None | A named or unnamed human (or a stand-in for one) |
| role | None | An organizational or job role that many people may occupy |
| persona | None | A product persona used in design, not a specific human |




## Slots

| Name | Description |
| ---  | --- |
| [kind](kind.md) | Person, role, or persona |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: ActorKind
description: How an Actor should be interpreted on C4 context/landscape views.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  person:
    text: person
    description: A named or unnamed human (or a stand-in for one).
  role:
    text: role
    description: An organizational or job role that many people may occupy.
  persona:
    text: persona
    description: A product persona used in design, not a specific human.

```
</details>

</div>