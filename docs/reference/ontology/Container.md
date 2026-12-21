---
search:
  boost: 10.0
---

# Class: Container 


_An application or data store inside a System (C4 container)._



<div data-search-exclude markdown="1">



URI: [dp:Container](https://w3id.org/dataparade/ontology/Container)





```mermaid
 classDiagram
    class Container
    click Container href "../Container/"
      Evidenced <|-- Container
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Container
        click NamedThing href "../NamedThing/"
      
      Container : asserted_by
        
          
    
        
        
        Container --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Container : container_kind
        
          
    
        
        
        Container --> "0..1" ContainerKind : container_kind
        click ContainerKind href "../ContainerKind/"
    

        
      Container : contains
        
          
    
        
        
        Container --> "*" Component : contains
        click Component href "../Component/"
    

        
      Container : description
        
      Container : finding_refs
        
          
    
        
        
        Container --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Container : id
        
      Container : interacts_with
        
          
    
        
        
        Container --> "*" NamedThing : interacts_with
        click NamedThing href "../NamedThing/"
    

        
      Container : name
        
      Container : uses
        
          
    
        
        
        Container --> "*" NamedThing : uses
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Container** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [container_kind](container_kind.md) | 0..1 <br/> [ContainerKind](ContainerKind.md) |  | direct |
| [contains](contains.md) | * <br/> [Component](Component.md) | Structural nesting (specialize range per class) | direct |
| [interacts_with](interacts_with.md) | * <br/> [NamedThing](NamedThing.md) | Architecture dependency | direct |
| [uses](uses.md) | * <br/> [NamedThing](NamedThing.md) | Use/dependency edge distinct from data movement | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [System](System.md) | [contains](contains.md) | range | [Container](Container.md) |
| [Instance](Instance.md) | [instantiates](instantiates.md) | any_of[range] | [Container](Container.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Container |
| native | dp:Container |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Container
description: An application or data store inside a System (C4 container).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- container_kind
- contains
- interacts_with
- uses
slot_usage:
  contains:
    name: contains
    range: Component

```
</details>

### Induced

<details>
```yaml
name: Container
description: An application or data store inside a System (C4 container).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slot_usage:
  contains:
    name: contains
    range: Component
attributes:
  container_kind:
    name: container_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
    domain_of:
    - Container
    range: ContainerKind
  contains:
    name: contains
    description: Structural nesting (specialize range per class).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
    domain_of:
    - System
    - Container
    - DeploymentNode
    range: Component
    multivalued: true
  interacts_with:
    name: interacts_with
    description: Architecture dependency. Not data flow; arrow direction matches the
      label.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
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
    owner: Container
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
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Container
    domain_of:
    - Evidenced
    - DpiaSlot
    range: Fact
    multivalued: true
  finding_refs:
    name: finding_refs
    description: Security-event Findings (OCSF-ish) that support this node or edge.
      Not a substitute for asserted_by / Fact.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Container
    domain_of:
    - NamedThing
    - SoftwareAgent
    - PersonAgent
    - ProvenanceEntity
    - Rule
    - Answer
    - Control
    - WellArchitectedPractice
    - Question
    - ProposedAnswer
    - QuestionEvent
    range: uriorcurie
    required: true
  name:
    name: name
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Container
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string

```
</details></div>