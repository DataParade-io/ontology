---
search:
  boost: 10.0
---

# Class: QualifiedAssociation 


_Which agent ran an activity and under which plan._



<div data-search-exclude markdown="1">



URI: [prov:Association](http://www.w3.org/ns/prov#Association)





```mermaid
 classDiagram
    class QualifiedAssociation
    click QualifiedAssociation href "../QualifiedAssociation/"
      QualifiedAssociation : agent
        
      QualifiedAssociation : had_plan
        
          
    
        
        
        QualifiedAssociation --> "0..1" ProvenanceEntity : had_plan
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Class URI | [prov:Association](http://www.w3.org/ns/prov#Association) |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [agent](agent.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [had_plan](had_plan.md) | 0..1 <br/> [ProvenanceEntity](ProvenanceEntity.md) |  | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ProvenanceActivity](ProvenanceActivity.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [ScanRun](ScanRun.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [CloudObservation](CloudObservation.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [DerivationRun](DerivationRun.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [AgentSession](AgentSession.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [InferenceRun](InferenceRun.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [InterviewSession](InterviewSession.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [ReviewSession](ReviewSession.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |
| [QuestionEvent](QuestionEvent.md) | [qualified_association](qualified_association.md) | range | [QualifiedAssociation](QualifiedAssociation.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:Association |
| native | dp:QualifiedAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: QualifiedAssociation
description: Which agent ran an activity and under which plan.
from_schema: https://w3id.org/dataparade/ontology
slots:
- agent
- had_plan
class_uri: prov:Association

```
</details>

### Induced

<details>
```yaml
name: QualifiedAssociation
description: Which agent ran an activity and under which plan.
from_schema: https://w3id.org/dataparade/ontology
attributes:
  agent:
    name: agent
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:agent
    owner: QualifiedAssociation
    domain_of:
    - QualifiedAssociation
    range: uriorcurie
  had_plan:
    name: had_plan
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:hadPlan
    owner: QualifiedAssociation
    domain_of:
    - QualifiedAssociation
    range: ProvenanceEntity
class_uri: prov:Association

```
</details></div>