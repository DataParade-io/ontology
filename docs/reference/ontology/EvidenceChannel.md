---
search:
  boost: 2.0
---


# Enum: EvidenceChannel 




_Where the evidence for a fact was read._



<div data-search-exclude markdown="1">

URI: [dp:EvidenceChannel](https://w3id.org/dataparade/ontology/EvidenceChannel)

## Permissible Values
| Value | Meaning | Description |
| --- | --- | --- |
| code | None | Application source code |
| infrastructure_as_code | None | Infrastructure as code, such as Terraform files or a Terraform plan |
| cloud_api | None | A cloud provider API or infrastructure observation (Discovery source cloud) |




## Slots

| Name | Description |
| ---  | --- |
| [evidence_channel](evidence_channel.md) |  |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: EvidenceChannel
description: Where the evidence for a fact was read.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  code:
    text: code
    description: Application source code.
  infrastructure_as_code:
    text: infrastructure_as_code
    description: Infrastructure as code, such as Terraform files or a Terraform plan.
  cloud_api:
    text: cloud_api
    description: A cloud provider API or infrastructure observation (Discovery source
      cloud).

```
</details>

</div>