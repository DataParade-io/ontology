---
search:
  boost: 10.0
---

# Class: PublicAliasCatalog 


_Root document for a catalog seed file._



<div data-search-exclude markdown="1">



URI: [dp:PublicAliasCatalog](https://w3id.org/dataparade/ontology/PublicAliasCatalog)





```mermaid
 classDiagram
    class PublicAliasCatalog
    click PublicAliasCatalog href "../PublicAliasCatalog/"
      PublicAliasCatalog : entries
        
          
    
        
        
        PublicAliasCatalog --> "1..*" ExternalSystemCatalogEntry : entries
        click ExternalSystemCatalogEntry href "../ExternalSystemCatalogEntry/"
    

        
      PublicAliasCatalog : version
        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Tree Root | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [version](version.md) | 1 <br/> [String](String.md) |  | direct |
| [entries](entries.md) | 1..* <br/> [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) |  | direct |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PublicAliasCatalog |
| native | dp:PublicAliasCatalog |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PublicAliasCatalog
description: Root document for a catalog seed file.
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  version:
    name: version
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - PublicAliasCatalog
    range: string
    required: true
  entries:
    name: entries
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - PublicAliasCatalog
    range: ExternalSystemCatalogEntry
    required: true
    multivalued: true
    inlined: true
    inlined_as_list: true
tree_root: true

```
</details>

### Induced

<details>
```yaml
name: PublicAliasCatalog
description: Root document for a catalog seed file.
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  version:
    name: version
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: PublicAliasCatalog
    domain_of:
    - PublicAliasCatalog
    range: string
    required: true
  entries:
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
tree_root: true

```
</details></div>