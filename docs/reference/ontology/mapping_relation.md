---
search:
  boost: 5.0
---

# Slot: mapping_relation 


_How the control relates to the criterion. Absent means related._



<div data-search-exclude markdown="1">



URI: [dp:mapping_relation](https://w3id.org/dataparade/ontology/mapping_relation)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [FrameworkMapping](FrameworkMapping.md) | A reference from a control to one criterion of an external framework: the fra... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [MappingRelation](MappingRelation.md) |
| Domain Of | [FrameworkMapping](FrameworkMapping.md) |
### Slot Characteristics

| Property | Value |
| --- | --- |
| If Absent | `string(related)` |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:mapping_relation |
| native | dp:mapping_relation |




## LinkML Source

<details>
```yaml
name: mapping_relation
description: How the control relates to the criterion. Absent means related.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
ifabsent: string(related)
domain_of:
- FrameworkMapping
range: MappingRelation

```
</details></div>