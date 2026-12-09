---
search:
  boost: 5.0
---

# Slot: inside 


_The inside edge from this node to its innermost containing Boundary. Not data flow. Do not store boundary crossings; calculate them._



<div data-search-exclude markdown="1">



URI: [dp:inside](https://w3id.org/dataparade/ontology/inside)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Inside](Inside.md) |
| Domain Of | [Boundary](Boundary.md) |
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
| self | dp:inside |
| native | dp:inside |




## LinkML Source

<details>
```yaml
name: inside
description: The inside edge from this node to its innermost containing Boundary.
  Not data flow. Do not store boundary crossings; calculate them.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Boundary
range: Inside
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>