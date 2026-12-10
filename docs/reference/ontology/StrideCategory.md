---
search:
  boost: 2.0
---


# Enum: StrideCategory 




_STRIDE threat category that applies to a diagram element. The value is the scanner category id (S, T, R, I, D or E); the title is the category name._



<div data-search-exclude markdown="1">

URI: [dp:StrideCategory](https://w3id.org/dataparade/ontology/StrideCategory)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| S | None | An attacker pretends to be another person, process or system | Title: Spoofing<br>|
| T | None | An attacker changes data in a store, in a process or on a data flow without p... | Title: Tampering<br>|
| R | None | A party can deny an action because nothing reliable records who did it | Title: Repudiation<br>|
| I | None | Data is exposed to a party that must not see it | Title: Information disclosure<br>|
| D | None | An attacker makes an element unavailable or too slow to use | Title: Denial of service<br>|
| E | None | A party gains rights it was not given | Title: Elevation of privilege<br>|




## Slots

| Name | Description |
| ---  | --- |
| [stride_categories](stride_categories.md) | STRIDE threat categories that apply to this element |
| [stride_category](stride_category.md) | The STRIDE category of this threat |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: StrideCategory
description: STRIDE threat category that applies to a diagram element. The value is
  the scanner category id (S, T, R, I, D or E); the title is the category name.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  S:
    text: S
    description: An attacker pretends to be another person, process or system.
    title: Spoofing
  T:
    text: T
    description: An attacker changes data in a store, in a process or on a data flow
      without permission.
    title: Tampering
  R:
    text: R
    description: A party can deny an action because nothing reliable records who did
      it.
    title: Repudiation
  I:
    text: I
    description: Data is exposed to a party that must not see it.
    title: Information disclosure
  D:
    text: D
    description: An attacker makes an element unavailable or too slow to use.
    title: Denial of service
  E:
    text: E
    description: A party gains rights it was not given.
    title: Elevation of privilege

```
</details>

</div>