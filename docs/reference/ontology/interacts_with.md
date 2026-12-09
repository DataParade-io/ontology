---
search:
  boost: 5.0
---

# Slot: interacts_with 


_Architecture dependency. Not data flow; arrow direction matches the label._



<div data-search-exclude markdown="1">



URI: [dp:interacts_with](https://w3id.org/dataparade/ontology/interacts_with)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [System](System.md) | A software system |  no  |
| [Actor](Actor.md) | Person, role, or persona that interacts with systems |  no  |
| [ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |  no  |
| [Container](Container.md) | An application or data store inside a System (C4 container) |  no  |
| [Component](Component.md) | Logical building block inside a Container |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [System](System.md), [Actor](Actor.md), [ExternalSystem](ExternalSystem.md), [Container](Container.md), [Component](Component.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:interacts_with |
| native | dp:interacts_with |




## LinkML Source

<details>
```yaml
name: interacts_with
description: Architecture dependency. Not data flow; arrow direction matches the label.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- System
- Actor
- ExternalSystem
- Container
- Component
range: NamedThing
multivalued: true

```
</details></div>