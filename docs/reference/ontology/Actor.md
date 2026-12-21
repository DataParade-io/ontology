---
search:
  boost: 10.0
---

# Class: Actor 


_Person, role, or persona that interacts with systems._



<div data-search-exclude markdown="1">



URI: [dp:Actor](https://w3id.org/dataparade/ontology/Actor)





```mermaid
 classDiagram
    class Actor
    click Actor href "../Actor/"
      Evidenced <|-- Actor
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Actor
        click NamedThing href "../NamedThing/"
      
      Actor : asserted_by
        
          
    
        
        
        Actor --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Actor : description
        
      Actor : finding_refs
        
          
    
        
        
        Actor --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Actor : id
        
      Actor : interacts_with
        
          
    
        
        
        Actor --> "*" NamedThing : interacts_with
        click NamedThing href "../NamedThing/"
    

        
      Actor : kind
        
          
    
        
        
        Actor --> "0..1" ActorKind : kind
        click ActorKind href "../ActorKind/"
    

        
      Actor : name
        
      Actor : uses
        
          
    
        
        
        Actor --> "*" NamedThing : uses
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Actor** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [kind](kind.md) | 0..1 <br/> [ActorKind](ActorKind.md) | Person, role, or persona | direct |
| [interacts_with](interacts_with.md) | * <br/> [NamedThing](NamedThing.md) | Architecture dependency | direct |
| [uses](uses.md) | * <br/> [NamedThing](NamedThing.md) | Use/dependency edge distinct from data movement | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Actor |
| native | dp:Actor |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Actor
description: Person, role, or persona that interacts with systems.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- kind
- interacts_with
- uses

```
</details>

### Induced

<details>
```yaml
name: Actor
description: Person, role, or persona that interacts with systems.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  kind:
    name: kind
    description: Person, role, or persona.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Actor
    domain_of:
    - Actor
    range: ActorKind
  interacts_with:
    name: interacts_with
    description: Architecture dependency. Not data flow; arrow direction matches the
      label.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Actor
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
    owner: Actor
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
    owner: Actor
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
    owner: Actor
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Actor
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
    owner: Actor
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Actor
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