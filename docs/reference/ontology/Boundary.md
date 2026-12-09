---
search:
  boost: 10.0
---

# Class: Boundary 


_A boundary across which the level of trust changes (for example "user's browser", "AWS account", "Stripe"). Can itself be inside another boundary._



<div data-search-exclude markdown="1">



URI: [dp:Boundary](https://w3id.org/dataparade/ontology/Boundary)





```mermaid
 classDiagram
    class Boundary
    click Boundary href "../Boundary/"
      Evidenced <|-- Boundary
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Boundary
        click NamedThing href "../NamedThing/"
      
      Boundary : asserted_by
        
          
    
        
        
        Boundary --> "*" Discovery : asserted_by
        click Discovery href "../Discovery/"
    

        
      Boundary : boundary_kind
        
          
    
        
        
        Boundary --> "0..1" BoundaryKind : boundary_kind
        click BoundaryKind href "../BoundaryKind/"
    

        
      Boundary : description
        
      Boundary : finding_refs
        
          
    
        
        
        Boundary --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Boundary : id
        
      Boundary : inside
        
          
    
        
        
        Boundary --> "*" Inside : inside
        click Inside href "../Inside/"
    

        
      Boundary : name
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Boundary** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [boundary_kind](boundary_kind.md) | 0..1 <br/> [BoundaryKind](BoundaryKind.md) |  | direct |
| [inside](inside.md) | * <br/> [Inside](Inside.md) | The inside edge from this node to its innermost containing Boundary | direct |
| [asserted_by](asserted_by.md) | * <br/> [Discovery](Discovery.md) | Discoveries that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Inside](Inside.md) | [target](target.md) | range | [Boundary](Boundary.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Boundary |
| native | dp:Boundary |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Boundary
description: A boundary across which the level of trust changes (for example "user's
  browser", "AWS account", "Stripe"). Can itself be inside another boundary.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- boundary_kind
- inside

```
</details>

### Induced

<details>
```yaml
name: Boundary
description: A boundary across which the level of trust changes (for example "user's
  browser", "AWS account", "Stripe"). Can itself be inside another boundary.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  boundary_kind:
    name: boundary_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: BoundaryKind
  inside:
    name: inside
    description: The inside edge from this node to its innermost containing Boundary.
      Not data flow. Do not store boundary crossings; calculate them.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Boundary
    range: Inside
    multivalued: true
    inlined: true
    inlined_as_list: true
  asserted_by:
    name: asserted_by
    description: Discoveries that assert this graph fact. Filter by Discovery.source
      (scan, cloud, interview). Replaces evidenced_by (0.1). In W3C PROV the graph
      fact prov:wasDerivedFrom each Discovery.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Boundary
    domain_of:
    - Evidenced
    range: Discovery
    multivalued: true
  finding_refs:
    name: finding_refs
    description: Security-event Findings (OCSF-ish) that support this node or edge.
      Not a substitute for asserted_by / Discovery.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Boundary
    domain_of:
    - NamedThing
    - SoftwareAgent
    - PersonAgent
    - ProvenanceEntity
    - Rule
    range: uriorcurie
    required: true
  name:
    name: name
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Boundary
    domain_of:
    - NamedThing
    range: string

```
</details></div>