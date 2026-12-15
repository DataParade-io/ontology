---
search:
  boost: 5.0
---

# Slot: cloud_region 


_The cloud provider's region id of a region boundary, for example eu-central-1 (AWS), europe-west3 (Google Cloud) or westeurope (Azure). Only on region boundaries. Omit it when it is not known; do not write unknown._



<div data-search-exclude markdown="1">



URI: [dp:cloud_region](https://w3id.org/dataparade/ontology/cloud_region)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Boundary](Boundary.md) |
### Value Constraints

| Property | Value |
| --- | --- |
| Regex Pattern | `^[a-z0-9]+(-[a-z0-9]+)*$` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:cloud_region |
| native | dp:cloud_region |




## LinkML Source

<details>
```yaml
name: cloud_region
description: The cloud provider's region id of a region boundary, for example eu-central-1
  (AWS), europe-west3 (Google Cloud) or westeurope (Azure). Only on region boundaries.
  Omit it when it is not known; do not write unknown.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Boundary
range: string
pattern: ^[a-z0-9]+(-[a-z0-9]+)*$

```
</details></div>