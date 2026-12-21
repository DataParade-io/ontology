---
search:
  boost: 10.0
---

# Class: ProvenanceActivity 


_Something that happened over time and produced or changed graph facts._



<div data-search-exclude markdown="1">


* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [dp:ProvenanceActivity](https://w3id.org/dataparade/ontology/ProvenanceActivity)





```mermaid
 classDiagram
    class ProvenanceActivity
    click ProvenanceActivity href "../ProvenanceActivity/"
      ProvenanceActivity <|-- ScanRun
        click ScanRun href "../ScanRun/"
      ProvenanceActivity <|-- CloudObservation
        click CloudObservation href "../CloudObservation/"
      ProvenanceActivity <|-- DerivationRun
        click DerivationRun href "../DerivationRun/"
      ProvenanceActivity <|-- AgentSession
        click AgentSession href "../AgentSession/"
      ProvenanceActivity <|-- InterviewSession
        click InterviewSession href "../InterviewSession/"
      ProvenanceActivity <|-- ReviewSession
        click ReviewSession href "../ReviewSession/"
      ProvenanceActivity <|-- QuestionEvent
        click QuestionEvent href "../QuestionEvent/"
      
      ProvenanceActivity : ended_at_time
        
      ProvenanceActivity : label
        
      ProvenanceActivity : qualified_association
        
          
    
        
        
        ProvenanceActivity --> "0..1" QualifiedAssociation : qualified_association
        click QualifiedAssociation href "../QualifiedAssociation/"
    

        
      ProvenanceActivity : started_at_time
        
      ProvenanceActivity : used
        
          
    
        
        
        ProvenanceActivity --> "*" ProvenanceEntity : used
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      ProvenanceActivity : was_associated_with
        
      
```





## Inheritance
* **ProvenanceActivity**
    * [ScanRun](ScanRun.md)
    * [CloudObservation](CloudObservation.md)
    * [DerivationRun](DerivationRun.md)
    * [AgentSession](AgentSession.md)
    * [InterviewSession](InterviewSession.md)
    * [ReviewSession](ReviewSession.md)
    * [QuestionEvent](QuestionEvent.md)


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |
| [started_at_time](started_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | direct |
| [ended_at_time](ended_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | direct |
| [used](used.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) |  | direct |
| [was_associated_with](was_associated_with.md) | * <br/> [Uriorcurie](Uriorcurie.md) | SoftwareAgent or PersonAgent | direct |
| [qualified_association](qualified_association.md) | 0..1 <br/> [QualifiedAssociation](QualifiedAssociation.md) |  | direct |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ProvenanceActivity |
| native | dp:ProvenanceActivity |
| exact | prov:Activity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ProvenanceActivity
description: Something that happened over time and produced or changed graph facts.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:Activity
abstract: true
slots:
- label
- started_at_time
- ended_at_time
- used
- was_associated_with
- qualified_association

```
</details>

### Induced

<details>
```yaml
name: ProvenanceActivity
description: Something that happened over time and produced or changed graph facts.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:Activity
abstract: true
attributes:
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: ProvenanceActivity
    domain_of:
    - ProvenanceActivity
    - SoftwareAgent
    - PersonAgent
    - ProvenanceEntity
    - SlotTemplate
    - WellArchitectedPractice
    - Question
    - ProposedAnswer
    range: string
  started_at_time:
    name: started_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:startedAtTime
    owner: ProvenanceActivity
    domain_of:
    - ProvenanceActivity
    range: datetime
  ended_at_time:
    name: ended_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:endedAtTime
    owner: ProvenanceActivity
    domain_of:
    - ProvenanceActivity
    range: datetime
  used:
    name: used
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:used
    owner: ProvenanceActivity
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
    owner: ProvenanceActivity
    domain_of:
    - ProvenanceActivity
    range: uriorcurie
    multivalued: true
  qualified_association:
    name: qualified_association
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:qualifiedAssociation
    owner: ProvenanceActivity
    domain_of:
    - ProvenanceActivity
    range: QualifiedAssociation
    inlined: true

```
</details></div>