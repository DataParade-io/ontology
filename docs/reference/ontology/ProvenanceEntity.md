---
search:
  boost: 10.0
---

# Class: ProvenanceEntity 


_A thing whose provenance DataParade records._



<div data-search-exclude markdown="1">


* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [dp:ProvenanceEntity](https://w3id.org/dataparade/ontology/ProvenanceEntity)





```mermaid
 classDiagram
    class ProvenanceEntity
    click ProvenanceEntity href "../ProvenanceEntity/"
      ProvenanceEntity <|-- LinddunThreat
        click LinddunThreat href "../LinddunThreat/"
      ProvenanceEntity <|-- Dpia
        click Dpia href "../Dpia/"
      ProvenanceEntity <|-- SourceRevision
        click SourceRevision href "../SourceRevision/"
      ProvenanceEntity <|-- SourceRegion
        click SourceRegion href "../SourceRegion/"
      ProvenanceEntity <|-- ScanConfiguration
        click ScanConfiguration href "../ScanConfiguration/"
      ProvenanceEntity <|-- PatternCatalog
        click PatternCatalog href "../PatternCatalog/"
      ProvenanceEntity <|-- Rule
        click Rule href "../Rule/"
      ProvenanceEntity <|-- InterviewBrief
        click InterviewBrief href "../InterviewBrief/"
      ProvenanceEntity <|-- InterviewSkill
        click InterviewSkill href "../InterviewSkill/"
      ProvenanceEntity <|-- ScanFact
        click ScanFact href "../ScanFact/"
      ProvenanceEntity <|-- PillarAssessment
        click PillarAssessment href "../PillarAssessment/"
      ProvenanceEntity <|-- RiskRating
        click RiskRating href "../RiskRating/"
      ProvenanceEntity <|-- Question
        click Question href "../Question/"
      ProvenanceEntity <|-- ProposedAnswer
        click ProposedAnswer href "../ProposedAnswer/"
      
      ProvenanceEntity : id
        
      ProvenanceEntity : label
        
      
```





## Inheritance
* **ProvenanceEntity**
    * [LinddunThreat](LinddunThreat.md) [ [ThreatRecord](ThreatRecord.md)]
    * [Dpia](Dpia.md) [ [Evidenced](Evidenced.md)]
    * [SourceRevision](SourceRevision.md)
    * [SourceRegion](SourceRegion.md)
    * [ScanConfiguration](ScanConfiguration.md)
    * [PatternCatalog](PatternCatalog.md)
    * [Rule](Rule.md)
    * [InterviewBrief](InterviewBrief.md)
    * [InterviewSkill](InterviewSkill.md)
    * [ScanFact](ScanFact.md)
    * [PillarAssessment](PillarAssessment.md) [ [PillarScoped](PillarScoped.md)]
    * [RiskRating](RiskRating.md)
    * [Question](Question.md)
    * [ProposedAnswer](ProposedAnswer.md)


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Threat](Threat.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [ProvenanceActivity](ProvenanceActivity.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [ScanRun](ScanRun.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [CloudObservation](CloudObservation.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [DerivationRun](DerivationRun.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [AgentSession](AgentSession.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [InferenceRun](InferenceRun.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [InterviewSession](InterviewSession.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [ReviewSession](ReviewSession.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [QualifiedAssociation](QualifiedAssociation.md) | [had_plan](had_plan.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [ScanFact](ScanFact.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [ComponentFact](ComponentFact.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [DataFlowFact](DataFlowFact.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [DataItemFact](DataItemFact.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [PillarAssessment](PillarAssessment.md) | [was_derived_from](was_derived_from.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |
| [QuestionEvent](QuestionEvent.md) | [used](used.md) | range | [ProvenanceEntity](ProvenanceEntity.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ProvenanceEntity |
| native | dp:ProvenanceEntity |
| exact | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ProvenanceEntity
description: A thing whose provenance DataParade records.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:Entity
abstract: true
slots:
- id
- label

```
</details>

### Induced

<details>
```yaml
name: ProvenanceEntity
description: A thing whose provenance DataParade records.
from_schema: https://w3id.org/dataparade/ontology
exact_mappings:
- prov:Entity
abstract: true
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: ProvenanceEntity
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
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: ProvenanceEntity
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

```
</details></div>