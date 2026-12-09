---
search:
  boost: 5.0
---

# Slot: packages 


_Package or module names (npm, PyPI, Composer, Maven coordinates)._



<div data-search-exclude markdown="1">



URI: [dp:packages](https://w3id.org/dataparade/ontology/packages)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AliasBundle](AliasBundle.md) | Match surfaces |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [AliasBundle](AliasBundle.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [AliasBundle](AliasBundle.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:packages |
| native | dp:packages |




## LinkML Source

<details>
```yaml
name: packages
description: Package or module names (npm, PyPI, Composer, Maven coordinates).
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
rank: 1000
owner: AliasBundle
domain_of:
- AliasBundle
range: string
multivalued: true

```
</details></div>