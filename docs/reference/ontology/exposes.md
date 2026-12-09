---
search:
  boost: 5.0
---

# Slot: exposes 


_Endpoints or nodes this infrastructure makes reachable._



<div data-search-exclude markdown="1">



URI: [dp:exposes](https://w3id.org/dataparade/ontology/exposes)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [NamedThing](NamedThing.md) |
| Domain Of | [InfrastructureNode](InfrastructureNode.md) |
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
| self | dp:exposes |
| native | dp:exposes |




## LinkML Source

<details>
```yaml
name: exposes
description: Endpoints or nodes this infrastructure makes reachable.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- InfrastructureNode
range: NamedThing
multivalued: true

```
</details></div>