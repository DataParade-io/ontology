---
search:
  boost: 10.0
---

# Class: SlotTemplate 


_One slot an interview goal adds. Answers to it land as Facts with asserted_slot set to slot_name and asserted_value in the shape value_kind gives; until one lands, the slot is unknown and the interview asks interview_question. A template is a definition, not an answer, so it has no source or status._



<div data-search-exclude markdown="1">



URI: [dp:SlotTemplate](https://w3id.org/dataparade/ontology/SlotTemplate)





```mermaid
 classDiagram
    class SlotTemplate
    click SlotTemplate href "../SlotTemplate/"
      SlotTemplate <|-- PillarSlotTemplate
        click PillarSlotTemplate href "../PillarSlotTemplate/"
      
      SlotTemplate : description
        
      SlotTemplate : interview_question
        
      SlotTemplate : label
        
      SlotTemplate : slot_name
        
      SlotTemplate : slot_target
        
          
    
        
        
        SlotTemplate --> "1" SlotTarget : slot_target
        click SlotTarget href "../SlotTarget/"
    

        
      SlotTemplate : value_enum
        
      SlotTemplate : value_kind
        
          
    
        
        
        SlotTemplate --> "1" SlotValueKind : value_kind
        click SlotValueKind href "../SlotValueKind/"
    

        
      
```





## Inheritance
* **SlotTemplate**
    * [PillarSlotTemplate](PillarSlotTemplate.md) [ [PillarScoped](PillarScoped.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [slot_name](slot_name.md) | 1 <br/> [String](String.md) | The token answers use as asserted_slot, in snake case | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | direct |
| [slot_target](slot_target.md) | 1 <br/> [SlotTarget](SlotTarget.md) | What an answer to the slot is about (the kind of element asserts names) | direct |
| [value_kind](value_kind.md) | 1 <br/> [SlotValueKind](SlotValueKind.md) | The shape of asserted_value in an answer to the slot | direct |
| [value_enum](value_enum.md) | 0..1 <br/> [String](String.md) | The name of the ontology enum whose values an enum-valued slot takes, for exa... | direct |
| [interview_question](interview_question.md) | 1 <br/> [String](String.md) | The question the interview asks while the slot is unknown, written for the pe... | direct |







## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'value_kind': {'equals_string': 'enum'}}``` |```{'value_enum': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:SlotTemplate |
| native | dp:SlotTemplate |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SlotTemplate
description: One slot an interview goal adds. Answers to it land as Facts with asserted_slot
  set to slot_name and asserted_value in the shape value_kind gives; until one lands,
  the slot is unknown and the interview asks interview_question. A template is a definition,
  not an answer, so it has no source or status.
from_schema: https://w3id.org/dataparade/ontology
slots:
- slot_name
- label
- description
- slot_target
- value_kind
- value_enum
- interview_question
slot_usage:
  interview_question:
    name: interview_question
    description: The question the interview asks while the slot is unknown, written
      for the person answering. A goal skill may reword it for the conversation; the
      meaning stays.
    required: true
rules:
- preconditions:
    slot_conditions:
      value_kind:
        name: value_kind
        equals_string: enum
  postconditions:
    slot_conditions:
      value_enum:
        name: value_enum
        required: true
  description: An enum-valued slot names its enum.

```
</details>

### Induced

<details>
```yaml
name: SlotTemplate
description: One slot an interview goal adds. Answers to it land as Facts with asserted_slot
  set to slot_name and asserted_value in the shape value_kind gives; until one lands,
  the slot is unknown and the interview asks interview_question. A template is a definition,
  not an answer, so it has no source or status.
from_schema: https://w3id.org/dataparade/ontology
slot_usage:
  interview_question:
    name: interview_question
    description: The question the interview asks while the slot is unknown, written
      for the person answering. A goal skill may reword it for the conversation; the
      meaning stays.
    required: true
attributes:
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
    owner: SlotTemplate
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
rules:
- preconditions:
    slot_conditions:
      value_kind:
        name: value_kind
        equals_string: enum
  postconditions:
    slot_conditions:
      value_enum:
        name: value_enum
        required: true
  description: An enum-valued slot names its enum.

```
</details></div>