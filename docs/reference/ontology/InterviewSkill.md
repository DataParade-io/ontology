---
search:
  boost: 10.0
---

# Class: InterviewSkill 


_The interview skill contract. It is the plan an InterviewSession follows._



<div data-search-exclude markdown="1">



URI: [dp:InterviewSkill](https://w3id.org/dataparade/ontology/InterviewSkill)





```mermaid
 classDiagram
    class InterviewSkill
    click InterviewSkill href "../InterviewSkill/"
      ProvenanceEntity <|-- InterviewSkill
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      InterviewSkill : id
        
      InterviewSkill : label
        
      InterviewSkill : skill_sha
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **InterviewSkill**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [skill_sha](skill_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the skill contract when asserted under an interview | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:InterviewSkill |
| native | dp:InterviewSkill |
| broad | prov:Plan |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: InterviewSkill
description: The interview skill contract. It is the plan an InterviewSession follows.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Plan
is_a: ProvenanceEntity
slots:
- skill_sha

```
</details>

### Induced

<details>
```yaml
name: InterviewSkill
description: The interview skill contract. It is the plan an InterviewSession follows.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Plan
is_a: ProvenanceEntity
attributes:
  skill_sha:
    name: skill_sha
    description: Full SHA of the skill contract when asserted under an interview.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InterviewSkill
    domain_of:
    - Fact
    - InterviewSkill
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: InterviewSkill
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
    owner: InterviewSkill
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