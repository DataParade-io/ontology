---
search:
  boost: 10.0
---

# Class: WellArchitectedSlotTemplates 


_The practices and slot templates of the Well-Architected goal, as one document that goal skills load (catalog/well_architected_slot_templates.yaml)._



<div data-search-exclude markdown="1">



URI: [dp:WellArchitectedSlotTemplates](https://w3id.org/dataparade/ontology/WellArchitectedSlotTemplates)





```mermaid
 classDiagram
    class WellArchitectedSlotTemplates
    click WellArchitectedSlotTemplates href "../WellArchitectedSlotTemplates/"
      WellArchitectedSlotTemplates : goal
        
      WellArchitectedSlotTemplates : practices
        
          
    
        
        
        WellArchitectedSlotTemplates --> "*" WellArchitectedPractice : practices
        click WellArchitectedPractice href "../WellArchitectedPractice/"
    

        
      WellArchitectedSlotTemplates : slot_templates
        
          
    
        
        
        WellArchitectedSlotTemplates --> "*" PillarSlotTemplate : slot_templates
        click PillarSlotTemplate href "../PillarSlotTemplate/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [goal](goal.md) | 1 <br/> [String](String.md) | The interview goal id, for example well_architected | direct |
| [practices](practices.md) | * <br/> [WellArchitectedPractice](WellArchitectedPractice.md) | Every practice the slot templates cite | direct |
| [slot_templates](slot_templates.md) | * <br/> [PillarSlotTemplate](PillarSlotTemplate.md) | The goal's slot templates | direct |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:WellArchitectedSlotTemplates |
| native | dp:WellArchitectedSlotTemplates |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WellArchitectedSlotTemplates
description: The practices and slot templates of the Well-Architected goal, as one
  document that goal skills load (catalog/well_architected_slot_templates.yaml).
from_schema: https://w3id.org/dataparade/ontology
slots:
- goal
- practices
- slot_templates
slot_usage:
  goal:
    name: goal
    required: true
  practices:
    name: practices
    description: Every practice the slot templates cite.
    inlined: true
    inlined_as_list: true

```
</details>

### Induced

<details>
```yaml
name: WellArchitectedSlotTemplates
description: The practices and slot templates of the Well-Architected goal, as one
  document that goal skills load (catalog/well_architected_slot_templates.yaml).
from_schema: https://w3id.org/dataparade/ontology
slot_usage:
  goal:
    name: goal
    required: true
  practices:
    name: practices
    description: Every practice the slot templates cite.
    inlined: true
    inlined_as_list: true
attributes:
  goal:
    name: goal
    description: The interview goal id, for example well_architected.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedSlotTemplates
    domain_of:
    - WellArchitectedSlotTemplates
    - Question
    range: string
    required: true
  practices:
    name: practices
    description: Every practice the slot templates cite.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedSlotTemplates
    domain_of:
    - PillarSlotTemplate
    - WellArchitectedSlotTemplates
    range: WellArchitectedPractice
    multivalued: true
    inlined: true
    inlined_as_list: true
  slot_templates:
    name: slot_templates
    description: The goal's slot templates.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: WellArchitectedSlotTemplates
    domain_of:
    - WellArchitectedSlotTemplates
    range: PillarSlotTemplate
    multivalued: true
    inlined: true
    inlined_as_list: true

```
</details></div>