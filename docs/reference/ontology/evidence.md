---
search:
  boost: 5.0
---

# Slot: evidence 


_Evidence for this edge (file path, package, deployment config, section)._



<div data-search-exclude markdown="1">



URI: [dp:evidence](https://w3id.org/dataparade/ontology/evidence)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Inside](Inside.md) | Source (an element or a Boundary) is inside the target Boundary |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [BoundaryEvidence](BoundaryEvidence.md) |
| Domain Of | [Inside](Inside.md) |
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
| self | dp:evidence |
| native | dp:evidence |




## LinkML Source

<details>
```yaml
name: evidence
description: Evidence for this edge (file path, package, deployment config, section).
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Inside
range: BoundaryEvidence
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>