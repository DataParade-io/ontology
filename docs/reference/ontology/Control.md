---
search:
  boost: 10.0
---

# Class: Control 


_One control of one organisation or system: what it is (control_kind, control_family), how far it is implemented (implementation_status), the evidence for that status, and its references to external frameworks. Every control starts as unknown and carries the interview question that would settle it; code evidence, a cloud observation, a policy claim or a person's answer moves it. The evidence is the Facts that assert its status (asserted_by, with asserted_slot implementation_status), security Findings (finding_refs) and the code lines the scanner cited (control_evidence). Not a NamedThing: NamedThing's id, name and description do not reach instances in LinkML 1.12 (see tests/data/valid/System-in_scope-text.yaml), so Control lists them itself._



<div data-search-exclude markdown="1">



URI: [dp:Control](https://w3id.org/dataparade/ontology/Control)





```mermaid
 classDiagram
    class Control
    click Control href "../Control/"
      Evidenced <|-- Control
        click Evidenced href "../Evidenced/"
      
      Control : asserted_by
        
          
    
        
        
        Control --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Control : control_evidence
        
          
    
        
        
        Control --> "*" ControlEvidence : control_evidence
        click ControlEvidence href "../ControlEvidence/"
    

        
      Control : control_family
        
          
    
        
        
        Control --> "0..1" ControlFamily : control_family
        click ControlFamily href "../ControlFamily/"
    

        
      Control : control_kind
        
          
    
        
        
        Control --> "1" ControlKind : control_kind
        click ControlKind href "../ControlKind/"
    

        
      Control : covers
        
      Control : description
        
      Control : finding_refs
        
          
    
        
        
        Control --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Control : framework_mappings
        
          
    
        
        
        Control --> "*" FrameworkMapping : framework_mappings
        click FrameworkMapping href "../FrameworkMapping/"
    

        
      Control : id
        
      Control : implementation_status
        
          
    
        
        
        Control --> "1" ControlImplementationStatus : implementation_status
        click ControlImplementationStatus href "../ControlImplementationStatus/"
    

        
      Control : interview_question
        
      Control : name
        
      Control : scanner_control_ids
        
      
```





## Inheritance
* **Control** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [name](name.md) | 1 <br/> [String](String.md) | The control's short title, for example "Encryption at rest for customer datab... | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) | What the control does in this organisation, in a sentence or two | direct |
| [control_kind](control_kind.md) | 1 <br/> [ControlKind](ControlKind.md) | What the control does, from the shared ControlKind vocabulary | direct |
| [control_family](control_family.md) | 0..1 <br/> [ControlFamily](ControlFamily.md) | The family of the control | direct |
| [implementation_status](implementation_status.md) | 1 <br/> [ControlImplementationStatus](ControlImplementationStatus.md) | How far the control is implemented, as far as the evidence shows | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | The question an interview asks to settle a control whose status is unknown, f... | direct |
| [covers](covers.md) | * <br/> [Uriorcurie](Uriorcurie.md) | The graph elements this control covers, for example the data stores that are ... | direct |
| [scanner_control_ids](scanner_control_ids.md) | * <br/> [String](String.md) | The scanner's control ids that are evidence of this control, as written in Co... | direct |
| [control_evidence](control_evidence.md) | * <br/> [ControlEvidence](ControlEvidence.md) | The code lines the scanner cited for this control, as on a threat record | direct |
| [framework_mappings](framework_mappings.md) | * <br/> [FrameworkMapping](FrameworkMapping.md) | The control's references to external framework criteria | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | [mitigated_by](mitigated_by.md) | range | [Control](Control.md) |
| [Threat](Threat.md) | [mitigated_by](mitigated_by.md) | range | [Control](Control.md) |
| [LinddunThreat](LinddunThreat.md) | [mitigated_by](mitigated_by.md) | range | [Control](Control.md) |
| [ControlReferencing](ControlReferencing.md) | [controls](controls.md) | range | [Control](Control.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'implementation_status': {'equals_string': 'unknown'}}``` |```{'interview_question': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'interview_question': {'value_presence': 'PRESENT'}}``` |```{'implementation_status': {'equals_string': 'unknown'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Control |
| native | dp:Control |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Control
description: 'One control of one organisation or system: what it is (control_kind,
  control_family), how far it is implemented (implementation_status), the evidence
  for that status, and its references to external frameworks. Every control starts
  as unknown and carries the interview question that would settle it; code evidence,
  a cloud observation, a policy claim or a person''s answer moves it. The evidence
  is the Facts that assert its status (asserted_by, with asserted_slot implementation_status),
  security Findings (finding_refs) and the code lines the scanner cited (control_evidence).
  Not a NamedThing: NamedThing''s id, name and description do not reach instances
  in LinkML 1.12 (see tests/data/valid/System-in_scope-text.yaml), so Control lists
  them itself.'
from_schema: https://w3id.org/dataparade/ontology
mixins:
- Evidenced
slots:
- id
- name
- description
- control_kind
- control_family
- implementation_status
- interview_question
- covers
- scanner_control_ids
- control_evidence
- framework_mappings
slot_usage:
  name:
    name: name
    description: The control's short title, for example "Encryption at rest for customer
      databases".
    required: true
  description:
    name: description
    description: What the control does in this organisation, in a sentence or two.
  control_kind:
    name: control_kind
    required: true
  implementation_status:
    name: implementation_status
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle a control whose status is
      unknown, for example "Is the orders database encrypted at rest?". Required while
      the status is unknown, and only then.
  control_evidence:
    name: control_evidence
    description: The code lines the scanner cited for this control, as on a threat
      record. Their control_id is one of scanner_control_ids.
rules:
- preconditions:
    slot_conditions:
      implementation_status:
        name: implementation_status
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: A control whose status is unknown carries the question that settles
    it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      implementation_status:
        name: implementation_status
        equals_string: unknown
  description: Only a control whose status is unknown carries an interview question.

```
</details>

### Induced

<details>
```yaml
name: Control
description: 'One control of one organisation or system: what it is (control_kind,
  control_family), how far it is implemented (implementation_status), the evidence
  for that status, and its references to external frameworks. Every control starts
  as unknown and carries the interview question that would settle it; code evidence,
  a cloud observation, a policy claim or a person''s answer moves it. The evidence
  is the Facts that assert its status (asserted_by, with asserted_slot implementation_status),
  security Findings (finding_refs) and the code lines the scanner cited (control_evidence).
  Not a NamedThing: NamedThing''s id, name and description do not reach instances
  in LinkML 1.12 (see tests/data/valid/System-in_scope-text.yaml), so Control lists
  them itself.'
from_schema: https://w3id.org/dataparade/ontology
mixins:
- Evidenced
slot_usage:
  name:
    name: name
    description: The control's short title, for example "Encryption at rest for customer
      databases".
    required: true
  description:
    name: description
    description: What the control does in this organisation, in a sentence or two.
  control_kind:
    name: control_kind
    required: true
  implementation_status:
    name: implementation_status
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle a control whose status is
      unknown, for example "Is the orders database encrypted at rest?". Required while
      the status is unknown, and only then.
  control_evidence:
    name: control_evidence
    description: The code lines the scanner cited for this control, as on a threat
      record. Their control_id is one of scanner_control_ids.
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Control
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
  name:
    name: name
    description: The control's short title, for example "Encryption at rest for customer
      databases".
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - NamedThing
    - Control
    range: string
    required: true
  description:
    name: description
    description: What the control does in this organisation, in a sentence or two.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
  control_kind:
    name: control_kind
    description: What the control does, from the shared ControlKind vocabulary.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: ControlKind
    required: true
  control_family:
    name: control_family
    description: 'The family of the control. Optional: the family of each control
      kind is in taxonomy/mappings/control_kind_frameworks.yaml; set it to group a
      control differently.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: ControlFamily
  implementation_status:
    name: implementation_status
    description: How far the control is implemented, as far as the evidence shows.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: ControlImplementationStatus
    required: true
  interview_question:
    name: interview_question
    description: The question an interview asks to settle a control whose status is
      unknown, for example "Is the orders database encrypted at rest?". Required while
      the status is unknown, and only then.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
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
  covers:
    name: covers
    description: The graph elements this control covers, for example the data stores
      that are encrypted at rest. Absent means the whole system.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: uriorcurie
    multivalued: true
  scanner_control_ids:
    name: scanner_control_ids
    description: The scanner's control ids that are evidence of this control, as written
      in ControlEvidence.control_id, for example tls or auth:signed_request.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: string
    multivalued: true
  control_evidence:
    name: control_evidence
    description: The code lines the scanner cited for this control, as on a threat
      record. Their control_id is one of scanner_control_ids.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Threat
    - LinddunThreat
    - Control
    range: ControlEvidence
    multivalued: true
    inlined: true
    inlined_as_list: true
  framework_mappings:
    name: framework_mappings
    description: The control's references to external framework criteria.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Control
    range: FrameworkMapping
    multivalued: true
    inlined: true
    inlined_as_list: true
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Control
    domain_of:
    - Evidenced
    - DpiaSlot
    range: Fact
    multivalued: true
  finding_refs:
    name: finding_refs
    description: Security-event Findings (OCSF-ish) that support this node or edge.
      Not a substitute for asserted_by / Fact.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Control
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
rules:
- preconditions:
    slot_conditions:
      implementation_status:
        name: implementation_status
        equals_string: unknown
  postconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        required: true
  description: A control whose status is unknown carries the question that settles
    it.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      implementation_status:
        name: implementation_status
        equals_string: unknown
  description: Only a control whose status is unknown carries an interview question.

```
</details></div>