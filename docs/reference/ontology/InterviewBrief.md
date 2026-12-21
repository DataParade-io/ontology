---
search:
  boost: 10.0
---

# Class: InterviewBrief 


_The knowledge base snapshot an interview question was asked from._



<div data-search-exclude markdown="1">



URI: [dp:InterviewBrief](https://w3id.org/dataparade/ontology/InterviewBrief)





```mermaid
 classDiagram
    class InterviewBrief
    click InterviewBrief href "../InterviewBrief/"
      ProvenanceEntity <|-- InterviewBrief
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      InterviewBrief : brief_sha
        
      InterviewBrief : id
        
      InterviewBrief : label
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **InterviewBrief**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [brief_sha](brief_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the brief pin when asserted under an interview skill/brief | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:InterviewBrief |
| native | dp:InterviewBrief |
| broad | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: InterviewBrief
description: The knowledge base snapshot an interview question was asked from.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slots:
- brief_sha

```
</details>

### Induced

<details>
```yaml
name: InterviewBrief
description: The knowledge base snapshot an interview question was asked from.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
attributes:
  brief_sha:
    name: brief_sha
    description: Full SHA of the brief pin when asserted under an interview skill/brief.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InterviewBrief
    domain_of:
    - Fact
    - InterviewBrief
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: InterviewBrief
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
    owner: InterviewBrief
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