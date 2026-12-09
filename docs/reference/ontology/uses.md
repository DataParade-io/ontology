---
search:
  boost: 5.0
---

# Slot: uses 


_Use/dependency edge distinct from data movement._



<div data-search-exclude markdown="1">



URI: [dp:uses](https://w3id.org/dataparade/ontology/uses)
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
| self | dp:uses |
| native | dp:uses |




## LinkML Source

<details>
```yaml
name: uses
description: Use/dependency edge distinct from data movement.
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