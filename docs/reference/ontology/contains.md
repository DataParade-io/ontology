---
search:
  boost: 5.0
---

# Slot: contains 


_Structural nesting (specialize range per class)._



<div data-search-exclude markdown="1">



URI: [dp:contains](https://w3id.org/dataparade/ontology/contains)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [System](System.md) | A software system |  yes  |
| [Container](Container.md) | An application or data store inside a System (C4 container) |  yes  |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |  yes  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [System](System.md), [Container](Container.md), [DeploymentNode](DeploymentNode.md) |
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
| self | dp:contains |
| native | dp:contains |




## LinkML Source

<details>
```yaml
name: contains
description: Structural nesting (specialize range per class).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- System
- Container
- DeploymentNode
range: NamedThing
multivalued: true

```
</details></div>