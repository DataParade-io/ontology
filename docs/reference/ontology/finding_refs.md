---
search:
  boost: 5.0
---

# Slot: finding_refs 


_Security-event Findings (OCSF-ish) that support this node or edge. Not a substitute for asserted_by / Fact._



<div data-search-exclude markdown="1">



URI: [dp:finding_refs](https://w3id.org/dataparade/ontology/finding_refs)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Evidenced](Evidenced.md) | Optional citation of supporting evidence |  no  |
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
| Range | [Finding](Finding.md) |
| Domain Of | [Evidenced](Evidenced.md) |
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
| self | dp:finding_refs |
| native | dp:finding_refs |




## LinkML Source

<details>
```yaml
name: finding_refs
description: Security-event Findings (OCSF-ish) that support this node or edge. Not
  a substitute for asserted_by / Fact.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Evidenced
range: Finding
multivalued: true

```
</details></div>