---
search:
  boost: 2.0
---


# Enum: DataAction 




_What an element does with data. Eleven verbs; the scanner maps synonyms to one of them._



<div data-search-exclude markdown="1">

URI: [dp:DataAction](https://w3id.org/dataparade/ontology/DataAction)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| collect | dpv:Collect | The element gathers data from a person or from outside the system |
| combine | dpv:Combine | The element joins or merges data from more than one source |
| delete | dpv:Erase | The element erases data or destroys it, with no way to retrieve it |
| disclose | dpv:Disclose | The element sends data to a party outside the system, such as a third party |
| display | dpv:Display | The element shows data to a person |
| generate | dpv:Generate | The element creates new data, such as a derived value, an inference or a scor... |
| log | None | The element writes data to a log or an audit trail |
| relay | None | The element passes data on without using it |
| store | dpv:Store | The element keeps data for later use |
| transform | dpv:Transform | The element changes the form of data, for example by pseudonymising or anonym... |
| use | dpv:Use | The element uses data for its own purpose |




## Slots

| Name | Description |
| ---  | --- |
| [data_actions](data_actions.md) | What this element does with data |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: DataAction
description: What an element does with data. Eleven verbs; the scanner maps synonyms
  to one of them.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  collect:
    text: collect
    description: The element gathers data from a person or from outside the system.
    meaning: dpv:Collect
  combine:
    text: combine
    description: The element joins or merges data from more than one source.
    meaning: dpv:Combine
  delete:
    text: delete
    description: The element erases data or destroys it, with no way to retrieve it.
    meaning: dpv:Erase
  disclose:
    text: disclose
    description: The element sends data to a party outside the system, such as a third
      party.
    meaning: dpv:Disclose
  display:
    text: display
    description: The element shows data to a person.
    meaning: dpv:Display
  generate:
    text: generate
    description: The element creates new data, such as a derived value, an inference
      or a score.
    meaning: dpv:Generate
  log:
    text: log
    description: The element writes data to a log or an audit trail.
  relay:
    text: relay
    description: The element passes data on without using it. It is a conduit, not
      a processor.
  store:
    text: store
    description: The element keeps data for later use.
    meaning: dpv:Store
  transform:
    text: transform
    description: The element changes the form of data, for example by pseudonymising
      or anonymising it.
    meaning: dpv:Transform
  use:
    text: use
    description: The element uses data for its own purpose.
    meaning: dpv:Use

```
</details>

</div>