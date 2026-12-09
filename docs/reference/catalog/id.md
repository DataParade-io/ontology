---
search:
  boost: 5.0
---

# Slot: id 

<div data-search-exclude markdown="1">



URI: [dp:id](https://w3id.org/dataparade/ontology/id)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) | Rollup target for third-party detection |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Identifier | Yes |
| Owner | [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:id |
| native | dp:id |




## LinkML Source

<details>
```yaml
name: id
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
rank: 1000
identifier: true
owner: ExternalSystemCatalogEntry
domain_of:
- ExternalSystemCatalogEntry
range: uriorcurie
required: true

```
</details></div>