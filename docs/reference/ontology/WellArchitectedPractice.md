---
search:
  boost: 10.0
---

# Class: WellArchitectedPractice 


_A cloud-neutral best practice that belongs to one pillar, for example "define recovery objectives for downtime and data loss". framework_refs maps it to the matching best practices of the cloud frameworks. Interview slots cite the practices their answers are evidence for, and a PillarAssessment says whether the workload follows one._



<div data-search-exclude markdown="1">



URI: [dp:WellArchitectedPractice](https://w3id.org/dataparade/ontology/WellArchitectedPractice)





```mermaid
 classDiagram
    class WellArchitectedPractice
    click WellArchitectedPractice href "../WellArchitectedPractice/"
      PillarScoped <|-- WellArchitectedPractice
        click PillarScoped href "../PillarScoped/"
      
      WellArchitectedPractice : description
        
      WellArchitectedPractice : framework_refs
        
          
    
        
        
        WellArchitectedPractice --> "*" FrameworkReference : framework_refs
        click FrameworkReference href "../FrameworkReference/"
    

        
      WellArchitectedPractice : id
        
      WellArchitectedPractice : label
        
      WellArchitectedPractice : pillar
        
          
    
        
        
        WellArchitectedPractice --> "1" WellArchitectedPillar : pillar
        click WellArchitectedPillar href "../WellArchitectedPillar/"
    

        
      
```





## Inheritance
* **WellArchitectedPractice** [ [PillarScoped](PillarScoped.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [label](label.md) | 1 <br/> [String](String.md) |  | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | direct |
| [framework_refs](framework_refs.md) | * <br/> [FrameworkReference](FrameworkReference.md) | The cloud framework best practices this practice maps to | direct |
| [pillar](pillar.md) | 1 <br/> [WellArchitectedPillar](WellArchitectedPillar.md) | The Well-Architected pillar this belongs to | [PillarScoped](PillarScoped.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [PillarSlotTemplate](PillarSlotTemplate.md) | [practices](practices.md) | range | [WellArchitectedPractice](WellArchitectedPractice.md) |
| [PillarAssessment](PillarAssessment.md) | [practice](practice.md) | range | [WellArchitectedPractice](WellArchitectedPractice.md) |
| [WellArchitectedSlotTemplates](WellArchitectedSlotTemplates.md) | [practices](practices.md) | range | [WellArchitectedPractice](WellArchitectedPractice.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:WellArchitectedPractice |
| native | dp:WellArchitectedPractice |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WellArchitectedPractice
description: A cloud-neutral best practice that belongs to one pillar, for example
  "define recovery objectives for downtime and data loss". framework_refs maps it
  to the matching best practices of the cloud frameworks. Interview slots cite the
  practices their answers are evidence for, and a PillarAssessment says whether the
  workload follows one.
from_schema: https://w3id.org/dataparade/ontology
mixins:
- PillarScoped
slots:
- id
- label
- description
- framework_refs
slot_usage:
  label:
    name: label
    required: true

```
</details>

### Induced

<details>
```yaml
name: WellArchitectedPractice
description: A cloud-neutral best practice that belongs to one pillar, for example
  "define recovery objectives for downtime and data loss". framework_refs maps it
  to the matching best practices of the cloud frameworks. Interview slots cite the
  practices their answers are evidence for, and a PillarAssessment says whether the
  workload follows one.
from_schema: https://w3id.org/dataparade/ontology
mixins:
- PillarScoped
slot_usage:
  label:
    name: label
    required: true
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: WellArchitectedPractice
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
    owner: WellArchitectedPractice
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
    required: true
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedPractice
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
  framework_refs:
    name: framework_refs
    description: The cloud framework best practices this practice maps to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedPractice
    domain_of:
    - WellArchitectedPractice
    range: FrameworkReference
    multivalued: true
    inlined: true
    inlined_as_list: true
  pillar:
    name: pillar
    description: The Well-Architected pillar this belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedPractice
    domain_of:
    - PillarScoped
    range: WellArchitectedPillar
    required: true

```
</details></div>