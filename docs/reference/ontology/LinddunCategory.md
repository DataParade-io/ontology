---
search:
  boost: 2.0
---


# Enum: LinddunCategory 




_LINDDUN privacy threat category of a threat record. The value is the category code (L, I, Nr, D, Dd, U or Nc); the title is the category name._



<div data-search-exclude markdown="1">

URI: [dp:LinddunCategory](https://w3id.org/dataparade/ontology/LinddunCategory)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| L | None | Data items or actions can be associated to learn more about a person or group | Title: Linking<br>|
| I | None | A person can be singled out or identified from the data | Title: Identifying<br>|
| Nr | None | A person cannot deny an action or claim: plausible deniability is lost | Title: Non-repudiation<br>|
| D | None | An observer can deduce that a person is involved by observing the system, thr... | Title: Detecting<br>|
| Dd | None | Personal data is collected, stored, processed or exposed beyond what the purp... | Title: Data disclosure<br>|
| U | None | Data subjects are unaware of the processing, or cannot intervene in it: acces... | Title: Unawareness and unintervenability<br>|
| Nc | None | Processing deviates from regulation, policy or consent | Title: Non-compliance<br>|




## Slots

| Name | Description |
| ---  | --- |
| [linddun_category](linddun_category.md) | The LINDDUN category of this threat |
| [linddun_categories](linddun_categories.md) | LINDDUN privacy threat categories that apply to this element, as stride_categ... |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: LinddunCategory
description: LINDDUN privacy threat category of a threat record. The value is the
  category code (L, I, Nr, D, Dd, U or Nc); the title is the category name.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  L:
    text: L
    description: Data items or actions can be associated to learn more about a person
      or group.
    title: Linking
  I:
    text: I
    description: A person can be singled out or identified from the data.
    title: Identifying
  Nr:
    text: Nr
    description: 'A person cannot deny an action or claim: plausible deniability is
      lost.'
    title: Non-repudiation
  D:
    text: D
    description: An observer can deduce that a person is involved by observing the
      system, through existence leaks or side channels.
    title: Detecting
  Dd:
    text: Dd
    description: Personal data is collected, stored, processed or exposed beyond what
      the purpose needs.
    title: Data disclosure
  U:
    text: U
    description: 'Data subjects are unaware of the processing, or cannot intervene
      in it: access, rectify, erase or object.'
    title: Unawareness and unintervenability
    aliases:
    - Unawareness
  Nc:
    text: Nc
    description: Processing deviates from regulation, policy or consent.
    title: Non-compliance

```
</details>

</div>