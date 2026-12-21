---
search:
  boost: 10.0
---

# Class: LinddunThreat 


_One LINDDUN privacy threat category applied to one diagram element or to the whole diagram, with its status and evidence (DATAP-575). The same pattern as a STRIDE Threat, with linddun_category for the category and property_evidence for the diagram properties that set the status. Not a ScanFact: the LINDDUN rule engine reads diagram properties, and a coding agent or a person can also propose a LINDDUN threat, so source says which. A threat a coding agent proposes (source agent) starts as triage proposed and needs a person's review to leave it, as an agent Fact needs one to land. A threat that rules cannot evidence from code (U, Nr, Nc) has threat_status unknown and carries the interview_question that settles it._



<div data-search-exclude markdown="1">



URI: [dp:LinddunThreat](https://w3id.org/dataparade/ontology/LinddunThreat)





```mermaid
 classDiagram
    class LinddunThreat
    click LinddunThreat href "../LinddunThreat/"
      ThreatRecord <|-- LinddunThreat
        click ThreatRecord href "../ThreatRecord/"
      ProvenanceEntity <|-- LinddunThreat
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      LinddunThreat : applies_to
        
      LinddunThreat : control_evidence
        
          
    
        
        
        LinddunThreat --> "*" ControlEvidence : control_evidence
        click ControlEvidence href "../ControlEvidence/"
    

        
      LinddunThreat : element_shape
        
          
    
        
        
        LinddunThreat --> "0..1" Dfd3Shape : element_shape
        click Dfd3Shape href "../Dfd3Shape/"
    

        
      LinddunThreat : id
        
      LinddunThreat : interview_question
        
      LinddunThreat : label
        
      LinddunThreat : linddun_category
        
          
    
        
        
        LinddunThreat --> "1" LinddunCategory : linddun_category
        click LinddunCategory href "../LinddunCategory/"
    

        
      LinddunThreat : mitigated_by
        
          
    
        
        
        LinddunThreat --> "*" Control : mitigated_by
        click Control href "../Control/"
    

        
      LinddunThreat : produced_by_rules
        
          
    
        
        
        LinddunThreat --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      LinddunThreat : property_evidence
        
          
    
        
        
        LinddunThreat --> "*" PropertyEvidence : property_evidence
        click PropertyEvidence href "../PropertyEvidence/"
    

        
      LinddunThreat : reviewed_at
        
      LinddunThreat : reviewer
        
      LinddunThreat : source
        
          
    
        
        
        LinddunThreat --> "1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      LinddunThreat : threat_status
        
          
    
        
        
        LinddunThreat --> "1" ThreatStatus : threat_status
        click ThreatStatus href "../ThreatStatus/"
    

        
      LinddunThreat : triage_status
        
          
    
        
        
        LinddunThreat --> "0..1" ThreatTriageStatus : triage_status
        click ThreatTriageStatus href "../ThreatTriageStatus/"
    

        
      LinddunThreat : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **LinddunThreat** [ [ThreatRecord](ThreatRecord.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [linddun_category](linddun_category.md) | 1 <br/> [LinddunCategory](LinddunCategory.md) | The LINDDUN category of this threat | direct |
| [property_evidence](property_evidence.md) | * <br/> [PropertyEvidence](PropertyEvidence.md) | The diagram properties that set the status or made the threat apply | direct |
| [control_evidence](control_evidence.md) | * <br/> [ControlEvidence](ControlEvidence.md) | The code lines that set the status | direct |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | direct |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The LINDDUN catalog rules that produced this threat, for example L-flow-ident... | direct |
| [interview_question](interview_question.md) | 0..1 <br/> [String](String.md) | The question an interview asks to settle a LINDDUN threat that rules cannot e... | direct |
| [applies_to](applies_to.md) | 0..1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[ComponentFact](ComponentFact.md)&nbsp;or&nbsp;<br />[DataFlowFact](DataFlowFact.md) | The component or data flow this threat is about | [ThreatRecord](ThreatRecord.md) |
| [element_shape](element_shape.md) | 0..1 <br/> [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape of the element, as the STRIDE table or the LINDDUN mapping tab... | [ThreatRecord](ThreatRecord.md) |
| [threat_status](threat_status.md) | 1 <br/> [ThreatStatus](ThreatStatus.md) | The status the rules gave this threat: unknown, or mitigated or open when evi... | [ThreatRecord](ThreatRecord.md) |
| [triage_status](triage_status.md) | 0..1 <br/> [ThreatTriageStatus](ThreatTriageStatus.md) | Triage status of this threat | [ThreatRecord](ThreatRecord.md) |
| [source](source.md) | 1 <br/> [FactSource](FactSource.md) | The kind of activity that produced this threat record (FactSource), as on a F... | [ThreatRecord](ThreatRecord.md) |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who set the triage status | [ThreatRecord](ThreatRecord.md) |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer set the triage status (paired with reviewer) | [ThreatRecord](ThreatRecord.md) |
| [mitigated_by](mitigated_by.md) | * <br/> [Control](Control.md) | The controls that mitigate this threat, by id | [ThreatRecord](ThreatRecord.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [RiskRating](RiskRating.md) | [rates](rates.md) | any_of[range] | [LinddunThreat](LinddunThreat.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'source': {'equals_string': 'derived'}}``` |```{'produced_by_rules': {'required': True}, 'property_evidence': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'source': {'equals_string': 'agent'}, 'triage_status': {'equals_string_in': ['confirmed', 'accepted_risk', 'not_applicable', 'false_positive']}}``` |```{'reviewer': {'required': True}, 'reviewed_at': {'required': True}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'interview_question': {'value_presence': 'PRESENT'}}``` |```{'threat_status': {'equals_string': 'unknown'}, 'linddun_category': {'equals_string_in': ['U', 'Nr', 'Nc']}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:LinddunThreat |
| native | dp:LinddunThreat |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: LinddunThreat
description: 'One LINDDUN privacy threat category applied to one diagram element or
  to the whole diagram, with its status and evidence (DATAP-575). The same pattern
  as a STRIDE Threat, with linddun_category for the category and property_evidence
  for the diagram properties that set the status. Not a ScanFact: the LINDDUN rule
  engine reads diagram properties, and a coding agent or a person can also propose
  a LINDDUN threat, so source says which. A threat a coding agent proposes (source
  agent) starts as triage proposed and needs a person''s review to leave it, as an
  agent Fact needs one to land. A threat that rules cannot evidence from code (U,
  Nr, Nc) has threat_status unknown and carries the interview_question that settles
  it.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
mixins:
- ThreatRecord
slots:
- linddun_category
- property_evidence
- control_evidence
- was_generated_by
- produced_by_rules
- interview_question
slot_usage:
  linddun_category:
    name: linddun_category
    required: true
  threat_status:
    name: threat_status
    required: true
  source:
    name: source
    required: true
  triage_status:
    name: triage_status
    description: 'Triage status of this threat. Absent means proposed: every LINDDUN
      threat, and every agent-proposed one in particular, starts there.'
    ifabsent: string(proposed)
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about. Absent when the
      threat is about the whole diagram, as most non-compliance (Nc) threats are.
  produced_by_rules:
    name: produced_by_rules
    description: The LINDDUN catalog rules that produced this threat, for example
      L-flow-identifier-aggregation (threatKey in the PRD). Required when the source
      is derived.
rules:
- preconditions:
    slot_conditions:
      source:
        name: source
        equals_string: derived
  postconditions:
    slot_conditions:
      produced_by_rules:
        name: produced_by_rules
        required: true
      property_evidence:
        name: property_evidence
        required: true
  description: A rule-made LINDDUN threat cites its rule and the properties that triggered
    it.
- preconditions:
    slot_conditions:
      source:
        name: source
        equals_string: agent
      triage_status:
        name: triage_status
        equals_string_in:
        - confirmed
        - accepted_risk
        - not_applicable
        - false_positive
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed LINDDUN threat leaves triage proposed only through
    a person's review.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      threat_status:
        name: threat_status
        equals_string: unknown
      linddun_category:
        name: linddun_category
        equals_string_in:
        - U
        - Nr
        - Nc
  description: Only a threat that rules cannot evidence from code (U, Nr or Nc) carries
    an interview question, and its status is unknown.

```
</details>

### Induced

<details>
```yaml
name: LinddunThreat
description: 'One LINDDUN privacy threat category applied to one diagram element or
  to the whole diagram, with its status and evidence (DATAP-575). The same pattern
  as a STRIDE Threat, with linddun_category for the category and property_evidence
  for the diagram properties that set the status. Not a ScanFact: the LINDDUN rule
  engine reads diagram properties, and a coding agent or a person can also propose
  a LINDDUN threat, so source says which. A threat a coding agent proposes (source
  agent) starts as triage proposed and needs a person''s review to leave it, as an
  agent Fact needs one to land. A threat that rules cannot evidence from code (U,
  Nr, Nc) has threat_status unknown and carries the interview_question that settles
  it.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ProvenanceEntity
mixins:
- ThreatRecord
slot_usage:
  linddun_category:
    name: linddun_category
    required: true
  threat_status:
    name: threat_status
    required: true
  source:
    name: source
    required: true
  triage_status:
    name: triage_status
    description: 'Triage status of this threat. Absent means proposed: every LINDDUN
      threat, and every agent-proposed one in particular, starts there.'
    ifabsent: string(proposed)
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about. Absent when the
      threat is about the whole diagram, as most non-compliance (Nc) threats are.
  produced_by_rules:
    name: produced_by_rules
    description: The LINDDUN catalog rules that produced this threat, for example
      L-flow-identifier-aggregation (threatKey in the PRD). Required when the source
      is derived.
attributes:
  linddun_category:
    name: linddun_category
    description: The LINDDUN category of this threat.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - LinddunThreat
    range: LinddunCategory
    required: true
  property_evidence:
    name: property_evidence
    description: The diagram properties that set the status or made the threat apply.
      Required for a LINDDUN threat whose source is derived.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - LinddunThreat
    range: PropertyEvidence
    multivalued: true
    inlined: true
    inlined_as_list: true
  control_evidence:
    name: control_evidence
    description: The code lines that set the status. Empty when the status is unknown.
      The scanner keeps at most six lines.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - Threat
    - LinddunThreat
    - Control
    range: ControlEvidence
    multivalued: true
    inlined: true
    inlined_as_list: true
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced this entity (prov:wasGeneratedBy): a
      ScanRun, CloudObservation, DerivationRun, AgentSession (including InferenceRun),
      InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: LinddunThreat
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  produced_by_rules:
    name: produced_by_rules
    description: The LINDDUN catalog rules that produced this threat, for example
      L-flow-identifier-aggregation (threatKey in the PRD). Required when the source
      is derived.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - RiskFactorRating
    - Question
    range: Rule
    multivalued: true
  interview_question:
    name: interview_question
    description: 'The question an interview asks to settle a LINDDUN threat that rules
      cannot evidence from code: unawareness and unintervenability (U), non-repudiation
      (Nr) or non-compliance (Nc). For example, whether people are told that their
      data reaches a vendor. Present only on such threats, whose threat_status is
      unknown. The scanner writes it as interviewQuestion.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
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
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about. Absent when the
      threat is about the whole diagram, as most non-compliance (Nc) threats are.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - ThreatRecord
    range: string
    any_of:
    - range: ComponentFact
    - range: DataFlowFact
  element_shape:
    name: element_shape
    description: The DFD3 shape of the element, as the STRIDE table or the LINDDUN
      mapping table sees it. For a threat the value is external_entity, process, data_store
      or data_flow; neither table has a row for a boundary. This is frameworkElementKind
      in threat-model.json.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - ThreatRecord
    range: Dfd3Shape
  threat_status:
    name: threat_status
    description: 'The status the rules gave this threat: unknown, or mitigated or
      open when evidence set it. Shared by STRIDE and LINDDUN threats.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - ThreatRecord
    range: ThreatStatus
    required: true
  triage_status:
    name: triage_status
    description: 'Triage status of this threat. Absent means proposed: every LINDDUN
      threat, and every agent-proposed one in particular, starts there.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    ifabsent: string(proposed)
    owner: LinddunThreat
    domain_of:
    - ThreatRecord
    range: ThreatTriageStatus
  source:
    name: source
    description: The kind of activity that produced this threat record (FactSource),
      as on a Fact. Immutable once written.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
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
    description: The person who set the triage status. Must be a person, not an agent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: string
  reviewed_at:
    name: reviewed_at
    description: When reviewer set the triage status (paired with reviewer).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: datetime
  mitigated_by:
    name: mitigated_by
    description: 'The controls that mitigate this threat, by id. Separate from control_evidence,
      the code lines that set threat_status: a mitigated threat usually cites both.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: LinddunThreat
    domain_of:
    - ThreatRecord
    range: Control
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: LinddunThreat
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
    owner: LinddunThreat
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
      source:
        name: source
        equals_string: derived
  postconditions:
    slot_conditions:
      produced_by_rules:
        name: produced_by_rules
        required: true
      property_evidence:
        name: property_evidence
        required: true
  description: A rule-made LINDDUN threat cites its rule and the properties that triggered
    it.
- preconditions:
    slot_conditions:
      source:
        name: source
        equals_string: agent
      triage_status:
        name: triage_status
        equals_string_in:
        - confirmed
        - accepted_risk
        - not_applicable
        - false_positive
  postconditions:
    slot_conditions:
      reviewer:
        name: reviewer
        required: true
      reviewed_at:
        name: reviewed_at
        required: true
  description: An agent-proposed LINDDUN threat leaves triage proposed only through
    a person's review.
- preconditions:
    slot_conditions:
      interview_question:
        name: interview_question
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      threat_status:
        name: threat_status
        equals_string: unknown
      linddun_category:
        name: linddun_category
        equals_string_in:
        - U
        - Nr
        - Nc
  description: Only a threat that rules cannot evidence from code (U, Nr or Nc) carries
    an interview question, and its status is unknown.

```
</details></div>