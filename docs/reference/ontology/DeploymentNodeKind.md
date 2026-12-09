---
search:
  boost: 2.0
---


# Enum: DeploymentNodeKind 




_Nestable deployment node kinds (C4 deployment)._



<div data-search-exclude markdown="1">

URI: [dp:DeploymentNodeKind](https://w3id.org/dataparade/ontology/DeploymentNodeKind)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| physical | None |  |
| vm | None |  |
| kubernetes | None |  |
| pod | None |  |
| execution_environment | None |  |
| other | None |  |




## Slots

| Name | Description |
| ---  | --- |
| [node_kind](node_kind.md) |  |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: DeploymentNodeKind
description: Nestable deployment node kinds (C4 deployment).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  physical:
    text: physical
  vm:
    text: vm
  kubernetes:
    text: kubernetes
  pod:
    text: pod
  execution_environment:
    text: execution_environment
  other:
    text: other

```
</details>

</div>