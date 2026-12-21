---
search:
  boost: 5.0
---

# Slot: asserted_by 


_Facts that assert this graph fact. Filter by Fact.source (FactSource). Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom each Fact._



<div data-search-exclude markdown="1">



URI: [dp:asserted_by](https://w3id.org/dataparade/ontology/asserted_by)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Evidenced](Evidenced.md) | Optional citation of supporting evidence |  no  |
| [DpiaSlot](DpiaSlot.md) | The status of one DPIA slot (dpia_slot) on one element (asserts): unknown, wi... |  yes  |
| [Association](Association.md) | Reified edge |  no  |
| [System](System.md) | A software system |  no  |
| [Actor](Actor.md) | Person, role, or persona that interacts with systems |  no  |
| [ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |  no  |
| [Container](Container.md) | An application or data store inside a System (C4 container) |  no  |
| [Component](Component.md) | Logical building block inside a Container |  no  |
| [Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |  no  |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |  no  |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |  no  |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |  no  |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  no  |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |  no  |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  no  |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Fact](Fact.md) |
| Domain Of | [Evidenced](Evidenced.md), [DpiaSlot](DpiaSlot.md) |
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
| self | dp:asserted_by |
| native | dp:asserted_by |
| broad | prov:wasDerivedFrom |




## LinkML Source

<details>
```yaml
name: asserted_by
description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
  Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom each
  Fact.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:wasDerivedFrom
rank: 1000
domain_of:
- Evidenced
- DpiaSlot
range: Fact
multivalued: true

```
</details></div>