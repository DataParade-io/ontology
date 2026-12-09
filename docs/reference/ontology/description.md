---
search:
  boost: 5.0
---

# Slot: description 

<div data-search-exclude markdown="1">



URI: [dp:description](https://w3id.org/dataparade/ontology/description)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [NamedThing](NamedThing.md) | Identifiable node in the architecture or privacy graph |  no  |
| [Discovery](Discovery.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Finding](Finding.md) | Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security La... |  no  |
| [System](System.md) | A software system |  no  |
| [Actor](Actor.md) | Person, role, or persona that interacts with systems |  no  |
| [ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |  no  |
| [Container](Container.md) | An application or data store inside a System (C4 container) |  no  |
| [Component](Component.md) | Logical building block inside a Container |  no  |
| [Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |  no  |
| [Environment](Environment.md) | Named deploy environment (production, staging, development, …) |  no  |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |  no  |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |  no  |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |  no  |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [NamedThing](NamedThing.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:description |
| native | dp:description |




## LinkML Source

<details>
```yaml
name: description
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- NamedThing
range: string

```
</details></div>