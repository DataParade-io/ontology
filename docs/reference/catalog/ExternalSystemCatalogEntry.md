---
search:
  boost: 10.0
---

# Class: ExternalSystemCatalogEntry 


_Rollup target for third-party detection. Ingest resolves any alias match to id (canonical ExternalSystem in instance graphs)._



<div data-search-exclude markdown="1">



URI: [dp:ExternalSystemCatalogEntry](https://w3id.org/dataparade/ontology/ExternalSystemCatalogEntry)





```mermaid
 classDiagram
    class ExternalSystemCatalogEntry
    click ExternalSystemCatalogEntry href "../ExternalSystemCatalogEntry/"
      ExternalSystemCatalogEntry : aliases
        
          
    
        
        
        ExternalSystemCatalogEntry --> "1" AliasBundle : aliases
        click AliasBundle href "../AliasBundle/"
    

        
      ExternalSystemCatalogEntry : canonical_name
        
      ExternalSystemCatalogEntry : category
        
          
    
        
        
        ExternalSystemCatalogEntry --> "1" ExternalSystemCategory : category
        click ExternalSystemCategory href "../ExternalSystemCategory/"
    

        
      ExternalSystemCatalogEntry : id
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [canonical_name](canonical_name.md) | 1 <br/> [String](String.md) |  | direct |
| [category](category.md) | 1 <br/> [ExternalSystemCategory](ExternalSystemCategory.md) |  | direct |
| [aliases](aliases.md) | 1 <br/> [AliasBundle](AliasBundle.md) |  | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [PublicAliasCatalog](PublicAliasCatalog.md) | [entries](entries.md) | range | [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ExternalSystemCatalogEntry |
| native | dp:ExternalSystemCatalogEntry |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ExternalSystemCatalogEntry
description: Rollup target for third-party detection. Ingest resolves any alias match
  to id (canonical ExternalSystem in instance graphs).
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    identifier: true
    domain_of:
    - ExternalSystemCatalogEntry
    range: uriorcurie
    required: true
  canonical_name:
    name: canonical_name
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - ExternalSystemCatalogEntry
    range: string
    required: true
  category:
    name: category
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - ExternalSystemCatalogEntry
    range: ExternalSystemCategory
    required: true
  aliases:
    name: aliases
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - ExternalSystemCatalogEntry
    range: AliasBundle
    required: true

```
</details>

### Induced

<details>
```yaml
name: ExternalSystemCatalogEntry
description: Rollup target for third-party detection. Ingest resolves any alias match
  to id (canonical ExternalSystem in instance graphs).
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    identifier: true
    owner: ExternalSystemCatalogEntry
    domain_of:
    - ExternalSystemCatalogEntry
    range: uriorcurie
    required: true
  canonical_name:
    name: canonical_name
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: ExternalSystemCatalogEntry
    domain_of:
    - ExternalSystemCatalogEntry
    range: string
    required: true
  category:
    name: category
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: ExternalSystemCatalogEntry
    domain_of:
    - ExternalSystemCatalogEntry
    range: ExternalSystemCategory
    required: true
  aliases:
    name: aliases
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: ExternalSystemCatalogEntry
    domain_of:
    - ExternalSystemCatalogEntry
    range: AliasBundle
    required: true

```
</details></div>