---
search:
  boost: 10.0
---

# Class: ReviewSession 


_A person's review of a scanned fact._



<div data-search-exclude markdown="1">



URI: [dp:ReviewSession](https://w3id.org/dataparade/ontology/ReviewSession)





```mermaid
 classDiagram
    class ReviewSession
    click ReviewSession href "../ReviewSession/"
      ProvenanceActivity <|-- ReviewSession
        click ProvenanceActivity href "../ProvenanceActivity/"
      
      ReviewSession : ended_at_time
        
      ReviewSession : label
        
      ReviewSession : qualified_association
        
          
    
        
        
        ReviewSession --> "0..1" QualifiedAssociation : qualified_association
        click QualifiedAssociation href "../QualifiedAssociation/"
    

        
      ReviewSession : started_at_time
        
      ReviewSession : used
        
          
    
        
        
        ReviewSession --> "*" ProvenanceEntity : used
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      ReviewSession : was_associated_with
        
      
```





## Inheritance
* [ProvenanceActivity](ProvenanceActivity.md)
    * **ReviewSession**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [started_at_time](started_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [ended_at_time](ended_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [used](used.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [was_associated_with](was_associated_with.md) | * <br/> [Uriorcurie](Uriorcurie.md) | SoftwareAgent or PersonAgent | [ProvenanceActivity](ProvenanceActivity.md) |
| [qualified_association](qualified_association.md) | 0..1 <br/> [QualifiedAssociation](QualifiedAssociation.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ReviewSession |
| native | dp:ReviewSession |
| broad | prov:Activity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ReviewSession
description: A person's review of a scanned fact.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: ProvenanceActivity

```
</details>

### Induced

<details>
```yaml
name: ReviewSession
description: A person's review of a scanned fact.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: ProvenanceActivity
attributes:
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    - SoftwareAgent
    - PersonAgent
    - ProvenanceEntity
    range: string
  started_at_time:
    name: started_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:startedAtTime
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    range: datetime
  ended_at_time:
    name: ended_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:endedAtTime
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    range: datetime
  used:
    name: used
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:used
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    range: ProvenanceEntity
    multivalued: true
  was_associated_with:
    name: was_associated_with
    description: SoftwareAgent or PersonAgent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasAssociatedWith
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    range: uriorcurie
    multivalued: true
  qualified_association:
    name: qualified_association
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:qualifiedAssociation
    owner: ReviewSession
    domain_of:
    - ProvenanceActivity
    range: QualifiedAssociation
    inlined: true

```
</details></div>