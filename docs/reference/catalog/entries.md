---
search:
  boost: 5.0
---

# Slot: entries 

<div data-search-exclude markdown="1">



URI: [dp:entries](https://w3id.org/dataparade/ontology/entries)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PublicAliasCatalog](PublicAliasCatalog.md) | Root document for a catalog seed file |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) |
| Domain Of | [PublicAliasCatalog](PublicAliasCatalog.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
| Multivalued | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Owner | [PublicAliasCatalog](PublicAliasCatalog.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:entries |
| native | dp:entries |




## LinkML Source

<details>
```yaml
name: entries
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
rank: 1000
owner: PublicAliasCatalog
domain_of:
- PublicAliasCatalog
range: ExternalSystemCatalogEntry
required: true
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>