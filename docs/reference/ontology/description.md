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
| [Mitigation](Mitigation.md) | One measure that addresses DPIA risks (Art |  yes  |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  yes  |
| [SlotTemplate](SlotTemplate.md) | One slot an interview goal adds |  no  |
| [WellArchitectedPractice](WellArchitectedPractice.md) | A cloud-neutral best practice that belongs to one pillar, for example "define... |  no  |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |  yes  |
| [Fact](Fact.md) | Sourced assertion of a graph fact in the same ontology graph — a learning rec... |  no  |
| [Discovery](Discovery.md) | Former name of Fact |  no  |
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
| [Answer](Answer.md) | An answer about a graph element, as answers |  no  |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [NamedThing](NamedThing.md), [Mitigation](Mitigation.md), [Control](Control.md), [SlotTemplate](SlotTemplate.md), [WellArchitectedPractice](WellArchitectedPractice.md), [PillarAssessment](PillarAssessment.md) |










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
- Mitigation
- Control
- SlotTemplate
- WellArchitectedPractice
- PillarAssessment
range: string

```
</details></div>