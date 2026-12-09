---
search:
  boost: 5.0
---

# Slot: environment 


_Environment this node or instance belongs to._



<div data-search-exclude markdown="1">



URI: [dp:environment](https://w3id.org/dataparade/ontology/environment)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |  no  |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |  no  |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Environment](Environment.md) |
| Domain Of | [DeploymentNode](DeploymentNode.md), [InfrastructureNode](InfrastructureNode.md), [Instance](Instance.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:environment |
| native | dp:environment |




## LinkML Source

<details>
```yaml
name: environment
description: Environment this node or instance belongs to.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- DeploymentNode
- InfrastructureNode
- Instance
range: Environment

```
</details></div>