---
search:
  boost: 2.0
---


# Enum: Dfd3Shape 




_The DFD3 shape an element is drawn with. DFD3 is Adam Shostack's data flow diagram notation (https://github.com/adamshostack/DFD3/)._



<div data-search-exclude markdown="1">

URI: [dp:Dfd3Shape](https://w3id.org/dataparade/ontology/Dfd3Shape)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| process | None | Code you control (DFD3 rule 1 |
| data_store | None | Any place data is kept, such as a file, a database or a cookie (DFD3 rule 1 |
| external_entity | None | Anything outside your control, such as a person or another organization's sys... |
| data_flow | None | Communication between processes, data stores and external entities (DFD3 rule... |
| boundary | None | A closed shape that marks where the level of trust changes (DFD3 rule 1 |




## Slots

| Name | Description |
| ---  | --- |
| [element_shape](element_shape.md) | The DFD3 shape of the element, as the STRIDE table or the LINDDUN mapping tab... |
| [dfd3_shape](dfd3_shape.md) | The DFD3 shape this element is drawn with |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: Dfd3Shape
description: The DFD3 shape an element is drawn with. DFD3 is Adam Shostack's data
  flow diagram notation (https://github.com/adamshostack/DFD3/).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  process:
    text: process
    description: Code you control (DFD3 rule 1.2). An asset that is not a data store.
  data_store:
    text: data_store
    description: Any place data is kept, such as a file, a database or a cookie (DFD3
      rule 1.3). An asset of sub type database, cache, storage or config.
  external_entity:
    text: external_entity
    description: Anything outside your control, such as a person or another organization's
      system (DFD3 rule 1.1). An actor or a third party.
  data_flow:
    text: data_flow
    description: Communication between processes, data stores and external entities
      (DFD3 rule 1.4). A flow whose relationship is not structural.
  boundary:
    text: boundary
    description: A closed shape that marks where the level of trust changes (DFD3
      rule 1.5). A Boundary node.

```
</details>

</div>