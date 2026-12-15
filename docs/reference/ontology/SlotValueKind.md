---
search:
  boost: 2.0
---


# Enum: SlotValueKind 




_The shape of the asserted_value an answer to a slot carries._



<div data-search-exclude markdown="1">

URI: [dp:SlotValueKind](https://w3id.org/dataparade/ontology/SlotValueKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| text | None | Free text a person confirmed, for example who owns the cloud bill |
| boolean | None | true or false |
| duration | None | An ISO 8601 duration, for example PT4H for four hours |
| integer | None | A whole number |
| enum | None | One value of the ontology enum that value_enum names |




## Slots

| Name | Description |
| ---  | --- |
| [value_kind](value_kind.md) | The shape of asserted_value in an answer to the slot |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: SlotValueKind
description: The shape of the asserted_value an answer to a slot carries.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  text:
    text: text
    description: Free text a person confirmed, for example who owns the cloud bill.
  boolean:
    text: boolean
    description: true or false.
  duration:
    text: duration
    description: An ISO 8601 duration, for example PT4H for four hours.
  integer:
    text: integer
    description: A whole number.
  enum:
    text: enum
    description: One value of the ontology enum that value_enum names.

```
</details>

</div>