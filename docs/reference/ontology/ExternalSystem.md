---
search:
  boost: 10.0
---

# Class: ExternalSystem 


_A system outside the in-scope boundary (C4 "external system")._



<div data-search-exclude markdown="1">



URI: [dp:ExternalSystem](https://w3id.org/dataparade/ontology/ExternalSystem)





```mermaid
 classDiagram
    class ExternalSystem
    click ExternalSystem href "../ExternalSystem/"
      Evidenced <|-- ExternalSystem
        click Evidenced href "../Evidenced/"
      NamedThing <|-- ExternalSystem
        click NamedThing href "../NamedThing/"
      
      ExternalSystem : asserted_by
        
          
    
        
        
        ExternalSystem --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      ExternalSystem : category
        
          
    
        
        
        ExternalSystem --> "0..1" ExternalSystemCategory : category
        click ExternalSystemCategory href "../ExternalSystemCategory/"
    

        
      ExternalSystem : description
        
      ExternalSystem : finding_refs
        
          
    
        
        
        ExternalSystem --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      ExternalSystem : id
        
      ExternalSystem : interacts_with
        
          
    
        
        
        ExternalSystem --> "*" NamedThing : interacts_with
        click NamedThing href "../NamedThing/"
    

        
      ExternalSystem : name
        
      ExternalSystem : uses
        
          
    
        
        
        ExternalSystem --> "*" NamedThing : uses
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **ExternalSystem** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [category](category.md) | 0..1 <br/> [ExternalSystemCategory](ExternalSystemCategory.md) | Rollup bucket for an ExternalSystem | direct |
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
| self | dp:ExternalSystem |
| native | dp:ExternalSystem |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ExternalSystem
description: A system outside the in-scope boundary (C4 "external system").
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- category
- interacts_with
- uses

```
</details>

### Induced

<details>
```yaml
name: ExternalSystem
description: A system outside the in-scope boundary (C4 "external system").
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  category:
    name: category
    description: Rollup bucket for an ExternalSystem.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ExternalSystem
    domain_of:
    - ExternalSystem
    range: ExternalSystemCategory
  interacts_with:
    name: interacts_with
    description: Architecture dependency. Not data flow; arrow direction matches the
      label.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ExternalSystem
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
    owner: ExternalSystem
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
    owner: ExternalSystem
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
    owner: ExternalSystem
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: ExternalSystem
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
    owner: ExternalSystem
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ExternalSystem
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