---
search:
  boost: 10.0
---

# Class: DpiaSlot 


_The status of one DPIA slot (dpia_slot) on one element (asserts): unknown, with the interview question that settles it; answered, with the Facts that give the value; or not applicable. The same pattern as a LinddunThreat that rules cannot evidence from code: status unknown and an interview_question. It mirrors a question in the dataparade-cli kb brief (asserts, slot, status, question text). The value itself is on the element, not here._



<div data-search-exclude markdown="1">



URI: [dp:DpiaSlot](https://w3id.org/dataparade/ontology/DpiaSlot)





```mermaid
 classDiagram
    class DpiaSlot
    click DpiaSlot href "../DpiaSlot/"
      DpiaSlot : asserted_by
        
      DpiaSlot : asserts
        
      DpiaSlot : dpia_slot
        
          
    
        
        
        DpiaSlot --> "1" DpiaSlotName : dpia_slot
        click DpiaSlotName href "../DpiaSlotName/"
    

        
      DpiaSlot : interview_question
        
      DpiaSlot : slot_status
        
          
    
        
        
        DpiaSlot --> "1" SlotStatus : slot_status
        click SlotStatus href "../SlotStatus/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [dpia_slot](dpia_slot.md) | 1 <br/> [DpiaSlotName](DpiaSlotName.md) | Which DPIA slot this status is for | direct |
| [asserts](asserts.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | URI of the element the slot is on: a sends_data_to edge for per-flow slots, t... | direct |
| [slot_status](slot_status.md) | 1 <br/> [SlotStatus](SlotStatus.md) | Whether the slot is unknown, answered, or not applicable | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | The question an interview asks to settle the slot, for example "What is the l... | direct |
| [asserted_by](asserted_by.md) | * <br/> [Uriorcurie](Uriorcurie.md) | URIs of the Facts that give the value: scan, agent, interview or review Facts... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dpia](Dpia.md) | [dpia_slots](dpia_slots.md) | range | [DpiaSlot](DpiaSlot.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'slot_status': {'equals_string': 'unknown'}}``` |```{'interview_question': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'interview_question': {'value_presence': 'PRESENT'}}``` |```{'slot_status': {'equals_string': 'unknown'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'slot_status': {'equals_string': 'answered'}}``` |```{'asserted_by': {'required': True}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:DpiaSlot |
| native | dp:DpiaSlot |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: DpiaSlot
description: 'The status of one DPIA slot (dpia_slot) on one element (asserts): unknown,
  with the interview question that settles it; answered, with the Facts that give
  the value; or not applicable. The same pattern as a LinddunThreat that rules cannot
  evidence from code: status unknown and an interview_question. It mirrors a question
  in the dataparade-cli kb brief (asserts, slot, status, question text). The value
  itself is on the element, not here.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- dpia_slot
- asserts
- slot_status
- interview_question
- asserted_by
slot_usage:
  dpia_slot:
    name: dpia_slot
    required: true
  asserts:
    name: asserts
    description: 'URI of the element the slot is on: a sends_data_to edge for per-flow
      slots, the Dpia for recipients, necessity, risks and mitigations.'
  slot_status:
    name: slot_status
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle the slot, for example "What
      is the lawful basis for sending customers' email addresses to Mailer?". Required
      when the status is unknown, and only then.
  asserted_by:
    name: asserted_by
    description: 'URIs of the Facts that give the value: scan, agent, interview or
      review Facts asserting the slot on the element. Required when the status is
      answered: never answered without provenance. URIs rather than Fact references
      because Fact has no identifier in the resolved schema (privacy.yaml re-declares
      NamedThing without id), so a Fact reference does not validate.'
    range: uriorcurie
rules:
- preconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: An unknown slot carries the interview question that settles it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: unknown
  description: Only an unknown slot carries an interview question.
- preconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: answered
  postconditions:
    slot_conditions:
      asserted_by:
        name: asserted_by
        required: true
  description: An answered slot cites the Facts that answered it.

```
</details>

### Induced

<details>
```yaml
name: DpiaSlot
description: 'The status of one DPIA slot (dpia_slot) on one element (asserts): unknown,
  with the interview question that settles it; answered, with the Facts that give
  the value; or not applicable. The same pattern as a LinddunThreat that rules cannot
  evidence from code: status unknown and an interview_question. It mirrors a question
  in the dataparade-cli kb brief (asserts, slot, status, question text). The value
  itself is on the element, not here.'
from_schema: https://w3id.org/dataparade/ontology
slot_usage:
  dpia_slot:
    name: dpia_slot
    required: true
  asserts:
    name: asserts
    description: 'URI of the element the slot is on: a sends_data_to edge for per-flow
      slots, the Dpia for recipients, necessity, risks and mitigations.'
  slot_status:
    name: slot_status
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle the slot, for example "What
      is the lawful basis for sending customers' email addresses to Mailer?". Required
      when the status is unknown, and only then.
  asserted_by:
    name: asserted_by
    description: 'URIs of the Facts that give the value: scan, agent, interview or
      review Facts asserting the slot on the element. Required when the status is
      answered: never answered without provenance. URIs rather than Fact references
      because Fact has no identifier in the resolved schema (privacy.yaml re-declares
      NamedThing without id), so a Fact reference does not validate.'
    range: uriorcurie
attributes:
  dpia_slot:
    name: dpia_slot
    description: Which DPIA slot this status is for.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DpiaSlot
    domain_of:
    - DpiaSlot
    range: DpiaSlotName
    required: true
  asserts:
    name: asserts
    description: 'URI of the element the slot is on: a sends_data_to edge for per-flow
      slots, the Dpia for recipients, necessity, risks and mitigations.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DpiaSlot
    domain_of:
    - Fact
    - DpiaSlot
    - PillarAssessment
    - Question
    - ProposedAnswer
    range: uriorcurie
    required: true
  slot_status:
    name: slot_status
    description: Whether the slot is unknown, answered, or not applicable.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DpiaSlot
    domain_of:
    - DpiaSlot
    range: SlotStatus
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle the slot, for example "What
      is the lawful basis for sending customers' email addresses to Mailer?". Required
      when the status is unknown, and only then.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DpiaSlot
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
  asserted_by:
    name: asserted_by
    description: 'URIs of the Facts that give the value: scan, agent, interview or
      review Facts asserting the slot on the element. Required when the status is
      answered: never answered without provenance. URIs rather than Fact references
      because Fact has no identifier in the resolved schema (privacy.yaml re-declares
      NamedThing without id), so a Fact reference does not validate.'
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: DpiaSlot
    domain_of:
    - Evidenced
    - DpiaSlot
    range: uriorcurie
    multivalued: true
rules:
- preconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: An unknown slot carries the interview question that settles it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: unknown
  description: Only an unknown slot carries an interview question.
- preconditions:
    slot_conditions:
      slot_status:
        name: slot_status
        equals_string: answered
  postconditions:
    slot_conditions:
      asserted_by:
        name: asserted_by
        required: true
  description: An answered slot cites the Facts that answered it.

```
</details></div>