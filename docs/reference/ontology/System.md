---
search:
  boost: 10.0
---

# Class: System 


_A software system. in_scope states its confirmed scope and marks it as the focus of a system-context diagram._



<div data-search-exclude markdown="1">



URI: [dp:System](https://w3id.org/dataparade/ontology/System)





```mermaid
 classDiagram
    class System
    click System href "../System/"
      Evidenced <|-- System
        click Evidenced href "../Evidenced/"
      NamedThing <|-- System
        click NamedThing href "../NamedThing/"
      
      System : asserted_by
        
          
    
        
        
        System --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      System : contains
        
          
    
        
        
        System --> "*" Container : contains
        click Container href "../Container/"
    

        
      System : description
        
      System : finding_refs
        
          
    
        
        
        System --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      System : id
        
      System : in_scope
        
      System : interacts_with
        
          
    
        
        
        System --> "*" NamedThing : interacts_with
        click NamedThing href "../NamedThing/"
    

        
      System : name
        
      System : uses
        
          
    
        
        
        System --> "*" NamedThing : uses
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **System** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [in_scope](in_scope.md) | 0..1 <br/> [String](String.md) | The confirmed scope of this System, in plain text, for example which reposito... | direct |
| [contains](contains.md) | * <br/> [Container](Container.md) | Structural nesting (specialize range per class) | direct |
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
| [Scope](Scope.md) | [in_portfolio](in_portfolio.md) | range | [System](System.md) |
| [Instance](Instance.md) | [instantiates](instantiates.md) | any_of[range] | [System](System.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:System |
| native | dp:System |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: System
description: A software system. in_scope states its confirmed scope and marks it as
  the focus of a system-context diagram.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- in_scope
- contains
- interacts_with
- uses
slot_usage:
  contains:
    name: contains
    range: Container

```
</details>

### Induced

<details>
```yaml
name: System
description: A software system. in_scope states its confirmed scope and marks it as
  the focus of a system-context diagram.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slot_usage:
  contains:
    name: contains
    range: Container
attributes:
  in_scope:
    name: in_scope
    description: 'The confirmed scope of this System, in plain text, for example which
      repositories or services it covers. A System with in_scope is the focus of the
      system-context diagram; leave it out until the scope is confirmed. Was a boolean
      until 0.9.0; dataparade-cli and knowledge base records always held text (interview
      slot shape D2). Text, not a flag (DATAP-1037; decided by the lead on the owner''s
      delegation (2026-12-15): kept, because scope is often partial (e.g. one sub-application)).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: System
    domain_of:
    - System
    range: string
  contains:
    name: contains
    description: Structural nesting (specialize range per class).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: System
    domain_of:
    - System
    - Container
    - DeploymentNode
    range: Container
    multivalued: true
  interacts_with:
    name: interacts_with
    description: Architecture dependency. Not data flow; arrow direction matches the
      label.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: System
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
    owner: System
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
    owner: System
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
    owner: System
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: System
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
    owner: System
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: System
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