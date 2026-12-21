---
search:
  boost: 10.0
---

# Class: PillarAssessment 


_Whether a workload follows one Well-Architected practice, for one pillar: the record an auditor, regulator or engineer reads. The same pattern as a LINDDUN threat record: the status starts unknown, and while it is unknown the record carries the interview_question that settles it; evidence (was_derived_from: interview Answers to the pillar's slots, or scanner facts) sets met, gap or not_applicable. No evidence never sets gap. Not an OCSF Finding (security event) and not a Fact: it cites them._



<div data-search-exclude markdown="1">



URI: [dp:PillarAssessment](https://w3id.org/dataparade/ontology/PillarAssessment)





```mermaid
 classDiagram
    class PillarAssessment
    click PillarAssessment href "../PillarAssessment/"
      PillarScoped <|-- PillarAssessment
        click PillarScoped href "../PillarScoped/"
      ProvenanceEntity <|-- PillarAssessment
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      PillarAssessment : asserts
        
      PillarAssessment : assessment_status
        
          
    
        
        
        PillarAssessment --> "1" PillarAssessmentStatus : assessment_status
        click PillarAssessmentStatus href "../PillarAssessmentStatus/"
    

        
      PillarAssessment : description
        
      PillarAssessment : id
        
      PillarAssessment : interview_question
        
      PillarAssessment : label
        
      PillarAssessment : pillar
        
          
    
        
        
        PillarAssessment --> "1" WellArchitectedPillar : pillar
        click WellArchitectedPillar href "../WellArchitectedPillar/"
    

        
      PillarAssessment : practice
        
          
    
        
        
        PillarAssessment --> "0..1" WellArchitectedPractice : practice
        click WellArchitectedPractice href "../WellArchitectedPractice/"
    

        
      PillarAssessment : raw_evidence_ref
        
      PillarAssessment : reviewed_at
        
      PillarAssessment : reviewer
        
      PillarAssessment : slot_template
        
          
    
        
        
        PillarAssessment --> "0..1" PillarSlotTemplate : slot_template
        click PillarSlotTemplate href "../PillarSlotTemplate/"
    

        
      PillarAssessment : source
        
          
    
        
        
        PillarAssessment --> "1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      PillarAssessment : was_derived_from
        
          
    
        
        
        PillarAssessment --> "*" ProvenanceEntity : was_derived_from
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      PillarAssessment : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **PillarAssessment** [ [PillarScoped](PillarScoped.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [assessment_status](assessment_status.md) | 1 <br/> [PillarAssessmentStatus](PillarAssessmentStatus.md) | Whether the workload follows the practice: unknown until evidence sets met, g... | direct |
| [practice](practice.md) | 0..1 <br/> [WellArchitectedPractice](WellArchitectedPractice.md) | The practice this assessment is about | direct |
| [slot_template](slot_template.md) | 0..1 <br/> [PillarSlotTemplate](PillarSlotTemplate.md) | The slot whose answer settles this assessment | direct |
| [asserts](asserts.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The graph element the assessment is about | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | The question that settles an unknown assessment, usually the interview_questi... | direct |
| [source](source.md) | 1 <br/> [FactSource](FactSource.md) | The kind of activity that set the status (FactSource), as on a Fact | direct |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | Human who approved landing an interview- or agent-sourced Fact into living KB... | direct |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer approved the land (paired with reviewer) | direct |
| [was_derived_from](was_derived_from.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) | The evidence that set the status (prov:wasDerivedFrom): the Answers to the pi... | direct |
| [raw_evidence_ref](raw_evidence_ref.md) | 0..1 <br/> [String](String.md) | Pointer to unedited transcript, notes, API dump, or the agent's cited code lo... | direct |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) | A short rationale for the status, for the person reading the assessment | direct |
| [pillar](pillar.md) | 1 <br/> [WellArchitectedPillar](WellArchitectedPillar.md) | The Well-Architected pillar this belongs to | [PillarScoped](PillarScoped.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |







## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'interview_question': {'value_presence': 'PRESENT'}}``` |```{'assessment_status': {'equals_string': 'unknown'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'assessment_status': {'equals_string_in': ['met', 'gap', 'not_applicable']}}``` |```{'was_derived_from': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'source': {'equals_string': 'agent'}, 'assessment_status': {'equals_string_in': ['met', 'gap', 'not_applicable']}}``` |```{'reviewer': {'required': True}, 'reviewed_at': {'required': True}}``` | |









## Aliases


* PillarFinding




## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PillarAssessment |
| native | dp:PillarAssessment |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PillarAssessment
description: 'Whether a workload follows one Well-Architected practice, for one pillar:
  the record an auditor, regulator or engineer reads. The same pattern as a LINDDUN
  threat record: the status starts unknown, and while it is unknown the record carries
  the interview_question that settles it; evidence (was_derived_from: interview Answers
  to the pillar''s slots, or scanner facts) sets met, gap or not_applicable. No evidence
  never sets gap. Not an OCSF Finding (security event) and not a Fact: it cites them.'
from_schema: https://w3id.org/dataparade/ontology
aliases:
- PillarFinding
is_a: ProvenanceEntity
mixins:
- PillarScoped
slots:
- assessment_status
- practice
- slot_template
- asserts
- interview_question
- source
- reviewer
- reviewed_at
- was_derived_from
- raw_evidence_ref
- was_generated_by
- description
slot_usage:
  assessment_status:
    name: assessment_status
    required: true
  asserts:
    name: asserts
    description: The graph element the assessment is about. Absent when it is about
      the whole system, as most are.
    required: false
  source:
    name: source
    description: The kind of activity that set the status (FactSource), as on a Fact.
      An agent proposal needs a person's review before its status leaves unknown.
    range: FactSource
    required: true
  interview_question:
    name: interview_question
    description: The question that settles an unknown assessment, usually the interview_question
      of slot_template. Present only while the status is unknown.
  was_derived_from:
    name: was_derived_from
    description: 'The evidence that set the status (prov:wasDerivedFrom): the Answers
      to the pillar''s slots (asserted_slot is the slot_name) and scanner facts such
      as a ComponentFact. Required for every status except unknown.'
  description:
    name: description
    description: A short rationale for the status, for the person reading the assessment.
rules:
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      assessment_status:
        name: assessment_status
        equals_string: unknown
  description: Only an unknown assessment carries an interview question.
- preconditions:
    slot_conditions:
      assessment_status:
        name: assessment_status
        equals_string_in:
        - met
        - gap
        - not_applicable
  postconditions:
    slot_conditions:
      was_derived_from:
        name: was_derived_from
        required: true
  description: A known status (met, gap, not_applicable) cites the evidence that set
    it.
- preconditions:
    slot_conditions:
      source:
        name: source
        equals_string: agent
      assessment_status:
        name: assessment_status
        equals_string_in:
        - met
        - gap
        - not_applicable
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed assessment leaves unknown only through a person's
    review.

```
</details>

### Induced

<details>
```yaml
name: PillarAssessment
description: 'Whether a workload follows one Well-Architected practice, for one pillar:
  the record an auditor, regulator or engineer reads. The same pattern as a LINDDUN
  threat record: the status starts unknown, and while it is unknown the record carries
  the interview_question that settles it; evidence (was_derived_from: interview Answers
  to the pillar''s slots, or scanner facts) sets met, gap or not_applicable. No evidence
  never sets gap. Not an OCSF Finding (security event) and not a Fact: it cites them.'
from_schema: https://w3id.org/dataparade/ontology
aliases:
- PillarFinding
is_a: ProvenanceEntity
mixins:
- PillarScoped
slot_usage:
  assessment_status:
    name: assessment_status
    required: true
  asserts:
    name: asserts
    description: The graph element the assessment is about. Absent when it is about
      the whole system, as most are.
    required: false
  source:
    name: source
    description: The kind of activity that set the status (FactSource), as on a Fact.
      An agent proposal needs a person's review before its status leaves unknown.
    range: FactSource
    required: true
  interview_question:
    name: interview_question
    description: The question that settles an unknown assessment, usually the interview_question
      of slot_template. Present only while the status is unknown.
  was_derived_from:
    name: was_derived_from
    description: 'The evidence that set the status (prov:wasDerivedFrom): the Answers
      to the pillar''s slots (asserted_slot is the slot_name) and scanner facts such
      as a ComponentFact. Required for every status except unknown.'
  description:
    name: description
    description: A short rationale for the status, for the person reading the assessment.
attributes:
  assessment_status:
    name: assessment_status
    description: 'Whether the workload follows the practice: unknown until evidence
      sets met, gap or not_applicable.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - PillarAssessment
    range: PillarAssessmentStatus
    required: true
  practice:
    name: practice
    description: The practice this assessment is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - PillarAssessment
    range: WellArchitectedPractice
  slot_template:
    name: slot_template
    description: The slot whose answer settles this assessment.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - PillarAssessment
    range: PillarSlotTemplate
  asserts:
    name: asserts
    description: The graph element the assessment is about. Absent when it is about
      the whole system, as most are.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - Fact
    - DpiaSlot
    - PillarAssessment
    - Question
    - ProposedAnswer
    range: uriorcurie
    required: false
  interview_question:
    name: interview_question
    description: The question that settles an unknown assessment, usually the interview_question
      of slot_template. Present only while the status is unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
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
  source:
    name: source
    description: The kind of activity that set the status (FactSource), as on a Fact.
      An agent proposal needs a person's review before its status leaves unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: FactSource
    required: true
  reviewer:
    name: reviewer
    description: Human who approved landing an interview- or agent-sourced Fact into
      living KB, or who set the value for a review-sourced Fact. Must be a person
      — not the interview model, coding agent, or automated rubric pass.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: string
  reviewed_at:
    name: reviewed_at
    description: When reviewer approved the land (paired with reviewer).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: datetime
  was_derived_from:
    name: was_derived_from
    description: 'The evidence that set the status (prov:wasDerivedFrom): the Answers
      to the pillar''s slots (asserted_slot is the slot_name) and scanner facts such
      as a ComponentFact. Required for every status except unknown.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasDerivedFrom
    owner: PillarAssessment
    domain_of:
    - ScanFact
    - PillarAssessment
    - ProposedAnswer
    range: ProvenanceEntity
    multivalued: true
  raw_evidence_ref:
    name: raw_evidence_ref
    description: Pointer to unedited transcript, notes, API dump, or the agent's cited
      code locations. Required for interview-sourced Facts that land in living KB;
      recommended for scan, cloud and agent. Not mapper-only JSON.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:hadPrimarySource
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - Fact
    - PillarAssessment
    range: string
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced this entity (prov:wasGeneratedBy): a
      ScanRun, CloudObservation, DerivationRun, AgentSession (including InferenceRun),
      InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: PillarAssessment
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  description:
    name: description
    description: A short rationale for the status, for the person reading the assessment.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
  pillar:
    name: pillar
    description: The Well-Architected pillar this belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PillarAssessment
    domain_of:
    - PillarScoped
    range: WellArchitectedPillar
    required: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: PillarAssessment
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
    owner: PillarAssessment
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
rules:
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      assessment_status:
        name: assessment_status
        equals_string: unknown
  description: Only an unknown assessment carries an interview question.
- preconditions:
    slot_conditions:
      assessment_status:
        name: assessment_status
        equals_string_in:
        - met
        - gap
        - not_applicable
  postconditions:
    slot_conditions:
      was_derived_from:
        name: was_derived_from
        required: true
  description: A known status (met, gap, not_applicable) cites the evidence that set
    it.
- preconditions:
    slot_conditions:
      source:
        name: source
        equals_string: agent
      assessment_status:
        name: assessment_status
        equals_string_in:
        - met
        - gap
        - not_applicable
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed assessment leaves unknown only through a person's
    review.

```
</details></div>