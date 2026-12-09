---
search:
  boost: 5.0
---

# Slot: routes_to 


_Where this infrastructure forwards traffic._



<div data-search-exclude markdown="1">



URI: [dp:routes_to](https://w3id.org/dataparade/ontology/routes_to)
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
| self | dp:routes_to |
| native | dp:routes_to |




## LinkML Source

<details>
```yaml
name: routes_to
description: Where this infrastructure forwards traffic.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- InfrastructureNode
range: NamedThing
multivalued: true

```
</details></div>