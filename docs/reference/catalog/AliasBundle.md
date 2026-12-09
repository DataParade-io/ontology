---
search:
  boost: 10.0
---

# Class: AliasBundle 


_Match surfaces. At least one list should be non-empty per entry. keys is a catch-all (service name, env prefix, registrable domain fragment)._



<div data-search-exclude markdown="1">



URI: [dp:AliasBundle](https://w3id.org/dataparade/ontology/AliasBundle)





```mermaid
 classDiagram
    class AliasBundle
    click AliasBundle href "../AliasBundle/"
      AliasBundle : hosts
        
      AliasBundle : import_fragments
        
      AliasBundle : keys
        
      AliasBundle : packages
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [packages](packages.md) | * <br/> [String](String.md) | Package or module names (npm, PyPI, Composer, Maven coordinates) | direct |
| [hosts](hosts.md) | * <br/> [String](String.md) | Hostname or registrable domain (no scheme) | direct |
| [import_fragments](import_fragments.md) | * <br/> [String](String.md) | Substrings matched against import/require statements | direct |
| [keys](keys.md) | * <br/> [String](String.md) | General match keys used by rollup (aligned with scanner matchKeys) | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ExternalSystemCatalogEntry](ExternalSystemCatalogEntry.md) | [aliases](aliases.md) | range | [AliasBundle](AliasBundle.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology/catalog-schema




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:AliasBundle |
| native | dp:AliasBundle |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AliasBundle
description: Match surfaces. At least one list should be non-empty per entry. keys
  is a catch-all (service name, env prefix, registrable domain fragment).
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  packages:
    name: packages
    description: Package or module names (npm, PyPI, Composer, Maven coordinates).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  hosts:
    name: hosts
    description: Hostname or registrable domain (no scheme).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  import_fragments:
    name: import_fragments
    description: Substrings matched against import/require statements.
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  keys:
    name: keys
    description: General match keys used by rollup (aligned with scanner matchKeys).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    domain_of:
    - AliasBundle
    range: string
    multivalued: true

```
</details>

### Induced

<details>
```yaml
name: AliasBundle
description: Match surfaces. At least one list should be non-empty per entry. keys
  is a catch-all (service name, env prefix, registrable domain fragment).
from_schema: https://w3id.org/dataparade/ontology/catalog-schema
attributes:
  packages:
    name: packages
    description: Package or module names (npm, PyPI, Composer, Maven coordinates).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: AliasBundle
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  hosts:
    name: hosts
    description: Hostname or registrable domain (no scheme).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: AliasBundle
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  import_fragments:
    name: import_fragments
    description: Substrings matched against import/require statements.
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: AliasBundle
    domain_of:
    - AliasBundle
    range: string
    multivalued: true
  keys:
    name: keys
    description: General match keys used by rollup (aligned with scanner matchKeys).
    from_schema: https://w3id.org/dataparade/ontology/catalog-schema
    rank: 1000
    owner: AliasBundle
    domain_of:
    - AliasBundle
    range: string
    multivalued: true

```
</details></div>