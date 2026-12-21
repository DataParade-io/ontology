---
search:
  boost: 10.0
---

# Class: PillarSlotTemplate 


_A design question of the Well-Architected goal: a slot template that belongs to one pillar and cites the practices its answer is evidence for. A new slot's name starts with wa_ and the code of its pillar (ops, sec, rel, perf, cost, sus), for example wa_rel_recovery_time_objective; a slot that asks for an existing shared ontology slot, such as purpose, keeps that slot's name. An answer lands as a Fact with that asserted_slot._



<div data-search-exclude markdown="1">



URI: [dp:PillarSlotTemplate](https://w3id.org/dataparade/ontology/PillarSlotTemplate)





```mermaid
 classDiagram
    class PillarSlotTemplate
    click PillarSlotTemplate href "../PillarSlotTemplate/"
      PillarScoped <|-- PillarSlotTemplate
        click PillarScoped href "../PillarScoped/"
      SlotTemplate <|-- PillarSlotTemplate
        click SlotTemplate href "../SlotTemplate/"
      
      PillarSlotTemplate : description
        
      PillarSlotTemplate : interview_question
        
      PillarSlotTemplate : label
        
      PillarSlotTemplate : pillar
        
          
    
        
        
        PillarSlotTemplate --> "1" WellArchitectedPillar : pillar
        click WellArchitectedPillar href "../WellArchitectedPillar/"
    

        
      PillarSlotTemplate : practices
        
          
    
        
        
        PillarSlotTemplate --> "*" WellArchitectedPractice : practices
        click WellArchitectedPractice href "../WellArchitectedPractice/"
    

        
      PillarSlotTemplate : slot_name
        
      PillarSlotTemplate : slot_target
        
          
    
        
        
        PillarSlotTemplate --> "1" SlotTarget : slot_target
        click SlotTarget href "../SlotTarget/"
    

        
      PillarSlotTemplate : value_enum
        
      PillarSlotTemplate : value_kind
        
          
    
        
        
        PillarSlotTemplate --> "1" SlotValueKind : value_kind
        click SlotValueKind href "../SlotValueKind/"
    

        
      
```





## Inheritance
* [SlotTemplate](SlotTemplate.md)
    * **PillarSlotTemplate** [ [PillarScoped](PillarScoped.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [practices](practices.md) | * <br/> [WellArchitectedPractice](WellArchitectedPractice.md) | The practices an answer to this slot is evidence for | direct |
| [pillar](pillar.md) | 1 <br/> [WellArchitectedPillar](WellArchitectedPillar.md) | The Well-Architected pillar this belongs to | [PillarScoped](PillarScoped.md) |
| [slot_name](slot_name.md) | 1 <br/> [String](String.md) | The token answers use as asserted_slot, in snake case | [SlotTemplate](SlotTemplate.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [SlotTemplate](SlotTemplate.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [SlotTemplate](SlotTemplate.md) |
| [slot_target](slot_target.md) | 1 <br/> [SlotTarget](SlotTarget.md) | What an answer to the slot is about (the kind of element asserts names) | [SlotTemplate](SlotTemplate.md) |
| [value_kind](value_kind.md) | 1 <br/> [SlotValueKind](SlotValueKind.md) | The shape of asserted_value in an answer to the slot | [SlotTemplate](SlotTemplate.md) |
| [value_enum](value_enum.md) | 0..1 <br/> [String](String.md) | The name of the ontology enum whose values an enum-valued slot takes, for exa... | [SlotTemplate](SlotTemplate.md) |
| [interview_question](interview_question.md) | 1 <br/> [String](String.md) | The question the interview asks while the slot is unknown, written for the pe... | [SlotTemplate](SlotTemplate.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [PillarAssessment](PillarAssessment.md) | [slot_template](slot_template.md) | range | [PillarSlotTemplate](PillarSlotTemplate.md) |
| [WellArchitectedSlotTemplates](WellArchitectedSlotTemplates.md) | [slot_templates](slot_templates.md) | range | [PillarSlotTemplate](PillarSlotTemplate.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PillarSlotTemplate |
| native | dp:PillarSlotTemplate |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PillarSlotTemplate
description: 'A design question of the Well-Architected goal: a slot template that
  belongs to one pillar and cites the practices its answer is evidence for. A new
  slot''s name starts with wa_ and the code of its pillar (ops, sec, rel, perf, cost,
  sus), for example wa_rel_recovery_time_objective; a slot that asks for an existing
  shared ontology slot, such as purpose, keeps that slot''s name. An answer lands
  as a Fact with that asserted_slot.'
from_schema: https://w3id.org/dataparade/ontology
is_a: SlotTemplate
mixins:
- PillarScoped
slots:
- practices

```
</details>

### Induced

<details>
```yaml
name: PillarSlotTemplate
description: 'A design question of the Well-Architected goal: a slot template that
  belongs to one pillar and cites the practices its answer is evidence for. A new
  slot''s name starts with wa_ and the code of its pillar (ops, sec, rel, perf, cost,
  sus), for example wa_rel_recovery_time_objective; a slot that asks for an existing
  shared ontology slot, such as purpose, keeps that slot''s name. An answer lands
  as a Fact with that asserted_slot.'
from_schema: https://w3id.org/dataparade/ontology
is_a: SlotTemplate
mixins:
- PillarScoped
attributes:
  practices:
    name: practices
    description: The practices an answer to this slot is evidence for.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - PillarSlotTemplate
    - WellArchitectedSlotTemplates
    range: WellArchitectedPractice
    multivalued: true
  pillar:
    name: pillar
    description: The Well-Architected pillar this belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - PillarScoped
    range: WellArchitectedPillar
    required: true
  slot_name:
    name: slot_name
    description: 'The token answers use as asserted_slot, in snake case. A slot the
      goal adds takes the goal''s prefix, for example wa_rel_recovery_time_objective;
      a slot that asks for an existing shared ontology slot keeps that slot''s name,
      for example purpose, so its answers land on the same slot as answers from other
      goals. Stable: renaming it orphans landed answers.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: PillarSlotTemplate
    domain_of:
    - SlotTemplate
    range: string
    required: true
    pattern: ^[a-z][a-z0-9_]*$
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: PillarSlotTemplate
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
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
  slot_target:
    name: slot_target
    description: What an answer to the slot is about (the kind of element asserts
      names).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - SlotTemplate
    - Question
    range: SlotTarget
    required: true
  value_kind:
    name: value_kind
    description: The shape of asserted_value in an answer to the slot.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - SlotTemplate
    range: SlotValueKind
    required: true
  value_enum:
    name: value_enum
    description: The name of the ontology enum whose values an enum-valued slot takes,
      for example Purpose.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - SlotTemplate
    range: string
  interview_question:
    name: interview_question
    description: The question the interview asks while the slot is unknown, written
      for the person answering. A goal skill may reword it for the conversation; the
      meaning stays.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarSlotTemplate
    domain_of:
    - LinddunThreat
    - Boundary
    - DpiaSlot
    - Control
    - SlotTemplate
    - PillarAssessment
    - RiskFactorRating
    - Question
    range: string
    required: true

```
</details></div>