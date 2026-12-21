---
search:
  boost: 10.0
---

# Class: SourceRegion 


_A line range of one file in a source revision. Facts are derived from the regions that are their evidence._



<div data-search-exclude markdown="1">



URI: [dp:SourceRegion](https://w3id.org/dataparade/ontology/SourceRegion)





```mermaid
 classDiagram
    class SourceRegion
    click SourceRegion href "../SourceRegion/"
      ProvenanceEntity <|-- SourceRegion
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      SourceRegion : end_line
        
      SourceRegion : evidence_channel
        
          
    
        
        
        SourceRegion --> "0..1" EvidenceChannel : evidence_channel
        click EvidenceChannel href "../EvidenceChannel/"
    

        
      SourceRegion : file_path
        
      SourceRegion : id
        
      SourceRegion : in_revision
        
          
    
        
        
        SourceRegion --> "0..1" SourceRevision : in_revision
        click SourceRevision href "../SourceRevision/"
    

        
      SourceRegion : label
        
      SourceRegion : start_line
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **SourceRegion**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [file_path](file_path.md) | 0..1 <br/> [String](String.md) |  | direct |
| [start_line](start_line.md) | 0..1 <br/> [Integer](Integer.md) |  | direct |
| [end_line](end_line.md) | 0..1 <br/> [Integer](Integer.md) |  | direct |
| [evidence_channel](evidence_channel.md) | 0..1 <br/> [EvidenceChannel](EvidenceChannel.md) |  | direct |
| [in_revision](in_revision.md) | 0..1 <br/> [SourceRevision](SourceRevision.md) |  | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ProposedAnswer](ProposedAnswer.md) | [was_derived_from](was_derived_from.md) | range | [SourceRegion](SourceRegion.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:SourceRegion |
| native | dp:SourceRegion |
| broad | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SourceRegion
description: A line range of one file in a source revision. Facts are derived from
  the regions that are their evidence.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slots:
- file_path
- start_line
- end_line
- evidence_channel
- in_revision

```
</details>

### Induced

<details>
```yaml
name: SourceRegion
description: A line range of one file in a source revision. Facts are derived from
  the regions that are their evidence.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
attributes:
  file_path:
    name: file_path
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRegion
    domain_of:
    - ControlEvidence
    - SourceRegion
    range: string
  start_line:
    name: start_line
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRegion
    domain_of:
    - SourceRegion
    range: integer
  end_line:
    name: end_line
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRegion
    domain_of:
    - SourceRegion
    range: integer
  evidence_channel:
    name: evidence_channel
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRegion
    domain_of:
    - SourceRegion
    - ScanFact
    range: EvidenceChannel
  in_revision:
    name: in_revision
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SourceRegion
    domain_of:
    - SourceRegion
    range: SourceRevision
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: SourceRegion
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
    owner: SourceRegion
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