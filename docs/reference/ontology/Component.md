---
search:
  boost: 10.0
---

# Class: Component 


_Logical building block inside a Container. Changes often; treat as generate-only for diagrams. Scanner subtypes stay in scanner taxonomies._



<div data-search-exclude markdown="1">



URI: [dp:Component](https://w3id.org/dataparade/ontology/Component)





```mermaid
 classDiagram
    class Component
    click Component href "../Component/"
      Evidenced <|-- Component
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Component
        click NamedThing href "../NamedThing/"
      
      Component : asserted_by
        
          
    
        
        
        Component --> "*" Discovery : asserted_by
        click Discovery href "../Discovery/"
    

        
      Component : description
        
      Component : finding_refs
        
          
    
        
        
        Component --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Component : id
        
      Component : interacts_with
        
          
    
        
        
        Component --> "*" NamedThing : interacts_with
        click NamedThing href "../NamedThing/"
    

        
      Component : name
        
      Component : uses
        
          
    
        
        
        Component --> "*" NamedThing : uses
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Component** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [interacts_with](interacts_with.md) | * <br/> [NamedThing](NamedThing.md) | Architecture dependency | direct |
| [uses](uses.md) | * <br/> [NamedThing](NamedThing.md) | Use/dependency edge distinct from data movement | direct |
| [asserted_by](asserted_by.md) | * <br/> [Discovery](Discovery.md) | Discoveries that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Container](Container.md) | [contains](contains.md) | range | [Component](Component.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Component |
| native | dp:Component |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Component
description: Logical building block inside a Container. Changes often; treat as generate-only
  for diagrams. Scanner subtypes stay in scanner taxonomies.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- interacts_with
- uses

```
</details>

### Induced

<details>
```yaml
name: Component
description: Logical building block inside a Container. Changes often; treat as generate-only
  for diagrams. Scanner subtypes stay in scanner taxonomies.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  interacts_with:
    name: interacts_with
    description: Architecture dependency. Not data flow; arrow direction matches the
      label.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Component
    domain_of:
    - System
    - Actor
    - ExternalSystem
    - Container
    - Component
    range: NamedThing
    multivalued: true
  uses:
    name: uses
    description: Use/dependency edge distinct from data movement.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Component
    domain_of:
    - System
    - Actor
    - ExternalSystem
    - Container
    - Component
    range: NamedThing
    multivalued: true
  asserted_by:
    name: asserted_by
    description: Discoveries that assert this graph fact. Filter by Discovery.source
      (scan, cloud, interview). Replaces evidenced_by (0.1). In W3C PROV the graph
      fact prov:wasDerivedFrom each Discovery.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Component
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
    owner: Component
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Component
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
    owner: Component
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Component
    domain_of:
    - NamedThing
    range: string

```
</details></div>