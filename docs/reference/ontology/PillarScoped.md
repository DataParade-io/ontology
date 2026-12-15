---
search:
  boost: 10.0
---

# Class: PillarScoped 


_Belongs to one Well-Architected pillar._



<div data-search-exclude markdown="1">



URI: [dp:PillarScoped](https://w3id.org/dataparade/ontology/PillarScoped)





```mermaid
 classDiagram
    class PillarScoped
    click PillarScoped href "../PillarScoped/"
      PillarScoped <|-- WellArchitectedPractice
        click WellArchitectedPractice href "../WellArchitectedPractice/"
      PillarScoped <|-- PillarSlotTemplate
        click PillarSlotTemplate href "../PillarSlotTemplate/"
      PillarScoped <|-- PillarAssessment
        click PillarAssessment href "../PillarAssessment/"
      
      PillarScoped : pillar
        
          
    
        
        
        PillarScoped --> "1" WellArchitectedPillar : pillar
        click WellArchitectedPillar href "../WellArchitectedPillar/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [pillar](pillar.md) | 1 <br/> [WellArchitectedPillar](WellArchitectedPillar.md) | The Well-Architected pillar this belongs to | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |
| [WellArchitectedPractice](WellArchitectedPractice.md) | A cloud-neutral best practice that belongs to one pillar, for example "define... |
| [PillarSlotTemplate](PillarSlotTemplate.md) | A design question of the Well-Architected goal: a slot template that belongs ... |
| [PillarAssessment](PillarAssessment.md) | Whether a workload follows one Well-Architected practice, for one pillar: the... |














## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PillarScoped |
| native | dp:PillarScoped |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PillarScoped
description: Belongs to one Well-Architected pillar.
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slots:
- pillar
slot_usage:
  pillar:
    name: pillar
    required: true

```
</details>

### Induced

<details>
```yaml
name: PillarScoped
description: Belongs to one Well-Architected pillar.
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slot_usage:
  pillar:
    name: pillar
    required: true
attributes:
  pillar:
    name: pillar
    description: The Well-Architected pillar this belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarScoped
    domain_of:
    - PillarScoped
    range: WellArchitectedPillar
    required: true

```
</details></div>