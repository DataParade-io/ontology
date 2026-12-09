---
search:
  boost: 5.0
---

# Slot: data_categories 


_Kinds of data on this flow._



<div data-search-exclude markdown="1">



URI: [dp:data_categories](https://w3id.org/dataparade/ontology/data_categories)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SendsDataTo](SendsDataTo.md) | Data/privacy flow from source to target |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [DataCategory](DataCategory.md) |
| Domain Of | [SendsDataTo](SendsDataTo.md) |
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
| self | dp:data_categories |
| native | dp:data_categories |




## LinkML Source

<details>
```yaml
name: data_categories
description: Kinds of data on this flow.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- SendsDataTo
range: DataCategory
multivalued: true

```
</details></div>