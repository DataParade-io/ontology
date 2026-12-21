---
search:
  boost: 10.0
---

# Class: Scope 


_Enterprise, organization, or department grouping for landscape diagrams._



<div data-search-exclude markdown="1">



URI: [dp:Scope](https://w3id.org/dataparade/ontology/Scope)





```mermaid
 classDiagram
    class Scope
    click Scope href "../Scope/"
      Evidenced <|-- Scope
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Scope
        click NamedThing href "../NamedThing/"
      
      Scope : asserted_by
        
          
    
        
        
        Scope --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Scope : description
        
      Scope : finding_refs
        
          
    
        
        
        Scope --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Scope : id
        
      Scope : in_portfolio
        
          
    
        
        
        Scope --> "*" System : in_portfolio
        click System href "../System/"
    

        
      Scope : name
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Scope** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [in_portfolio](in_portfolio.md) | * <br/> [System](System.md) | Systems that belong to this Scope | direct |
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
| self | dp:Scope |
| native | dp:Scope |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Scope
description: Enterprise, organization, or department grouping for landscape diagrams.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- in_portfolio

```
</details>

### Induced

<details>
```yaml
name: Scope
description: Enterprise, organization, or department grouping for landscape diagrams.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  in_portfolio:
    name: in_portfolio
    description: Systems that belong to this Scope.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Scope
    domain_of:
    - Scope
    range: System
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
    owner: Scope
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
    owner: Scope
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Scope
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
    owner: Scope
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Scope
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