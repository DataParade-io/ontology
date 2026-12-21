---
search:
  boost: 10.0
---

# Class: Threat 


_One STRIDE category applied to one diagram element, with the status the scanner rules gave it. A Threat exists for every category that applies to the element, so a Threat does not mean a threat is present: status unknown means the scanner found no evidence either way. The status is mitigated or open only when code evidence set it, and no evidence never sets open. The name is the scanner's (ElementThreat) and the CLI's (threat-model.json); a Threat is the result of applying the STRIDE table and its status rules to one element. The scanner never writes triage_status; a person sets it later (an absent triage status on a STRIDE Threat means nobody has triaged it)._



<div data-search-exclude markdown="1">



URI: [dp:Threat](https://w3id.org/dataparade/ontology/Threat)





```mermaid
 classDiagram
    class Threat
    click Threat href "../Threat/"
      ThreatRecord <|-- Threat
        click ThreatRecord href "../ThreatRecord/"
      ScanFact <|-- Threat
        click ScanFact href "../ScanFact/"
      
      Threat : applies_to
        
      Threat : confidence
        
      Threat : control_evidence
        
          
    
        
        
        Threat --> "*" ControlEvidence : control_evidence
        click ControlEvidence href "../ControlEvidence/"
    

        
      Threat : element_shape
        
          
    
        
        
        Threat --> "0..1" Dfd3Shape : element_shape
        click Dfd3Shape href "../Dfd3Shape/"
    

        
      Threat : evidence_channel
        
          
    
        
        
        Threat --> "0..1" EvidenceChannel : evidence_channel
        click EvidenceChannel href "../EvidenceChannel/"
    

        
      Threat : fact_id
        
      Threat : id
        
      Threat : identity_key
        
      Threat : label
        
      Threat : mitigated_by
        
          
    
        
        
        Threat --> "*" Control : mitigated_by
        click Control href "../Control/"
    

        
      Threat : produced_by_rules
        
          
    
        
        
        Threat --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      Threat : reviewed_at
        
      Threat : reviewer
        
      Threat : source
        
          
    
        
        
        Threat --> "0..1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      Threat : status_rule
        
          
    
        
        
        Threat --> "0..1" Rule : status_rule
        click Rule href "../Rule/"
    

        
      Threat : stride_category
        
          
    
        
        
        Threat --> "1" StrideCategory : stride_category
        click StrideCategory href "../StrideCategory/"
    

        
      Threat : threat_status
        
          
    
        
        
        Threat --> "1" ThreatStatus : threat_status
        click ThreatStatus href "../ThreatStatus/"
    

        
      Threat : triage_status
        
          
    
        
        
        Threat --> "0..1" ThreatTriageStatus : triage_status
        click ThreatTriageStatus href "../ThreatTriageStatus/"
    

        
      Threat : was_derived_from
        
          
    
        
        
        Threat --> "*" ProvenanceEntity : was_derived_from
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      Threat : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * [ScanFact](ScanFact.md)
        * **Threat** [ [ThreatRecord](ThreatRecord.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [stride_category](stride_category.md) | 1 <br/> [StrideCategory](StrideCategory.md) | The STRIDE category of this threat | direct |
| [control_evidence](control_evidence.md) | * <br/> [ControlEvidence](ControlEvidence.md) | The code lines that set the status | direct |
| [status_rule](status_rule.md) | 0..1 <br/> [Rule](Rule.md) | The status rule that set a mitigated or open status | direct |
| [applies_to](applies_to.md) | 1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[ComponentFact](ComponentFact.md)&nbsp;or&nbsp;<br />[DataFlowFact](DataFlowFact.md) | The component or data flow this threat is about | [ThreatRecord](ThreatRecord.md) |
| [element_shape](element_shape.md) | 0..1 <br/> [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape of the element, as the STRIDE table or the LINDDUN mapping tab... | [ThreatRecord](ThreatRecord.md) |
| [threat_status](threat_status.md) | 1 <br/> [ThreatStatus](ThreatStatus.md) | The status the rules gave this threat: unknown, or mitigated or open when evi... | [ThreatRecord](ThreatRecord.md) |
| [triage_status](triage_status.md) | 0..1 <br/> [ThreatTriageStatus](ThreatTriageStatus.md) | Where the threat is in triage: proposed until a person confirms it, accepts t... | [ThreatRecord](ThreatRecord.md) |
| [source](source.md) | 0..1 <br/> [FactSource](FactSource.md) | Always scan: the scanner writes every STRIDE Threat | [ThreatRecord](ThreatRecord.md) |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who set the triage status | [ThreatRecord](ThreatRecord.md) |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer set the triage status (paired with reviewer) | [ThreatRecord](ThreatRecord.md) |
| [mitigated_by](mitigated_by.md) | * <br/> [Control](Control.md) | The controls that mitigate this threat, by id | [ThreatRecord](ThreatRecord.md) |
| [fact_id](fact_id.md) | 0..1 <br/> [String](String.md) |  | [ScanFact](ScanFact.md) |
| [identity_key](identity_key.md) | 0..1 <br/> [String](String.md) | The fact's identity key, stable across scans of the same code | [ScanFact](ScanFact.md) |
| [confidence](confidence.md) | 0..1 <br/> [Float](Float.md) | How sure the scanner is of this edge, from 0 to 1 | [ScanFact](ScanFact.md) |
| [evidence_channel](evidence_channel.md) | 0..1 <br/> [EvidenceChannel](EvidenceChannel.md) |  | [ScanFact](ScanFact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | [ScanFact](ScanFact.md) |
| [was_derived_from](was_derived_from.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) | The entities this one was derived from, such as the source regions that are a... | [ScanFact](ScanFact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The scanner rules that produced this Threat | [ScanFact](ScanFact.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [RiskRating](RiskRating.md) | [rates](rates.md) | any_of[range] | [Threat](Threat.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'source': {'value_presence': 'PRESENT'}}``` |```{'source': {'equals_string': 'scan'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Threat |
| native | dp:Threat |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Threat
description: 'One STRIDE category applied to one diagram element, with the status
  the scanner rules gave it. A Threat exists for every category that applies to the
  element, so a Threat does not mean a threat is present: status unknown means the
  scanner found no evidence either way. The status is mitigated or open only when
  code evidence set it, and no evidence never sets open. The name is the scanner''s
  (ElementThreat) and the CLI''s (threat-model.json); a Threat is the result of applying
  the STRIDE table and its status rules to one element. The scanner never writes triage_status;
  a person sets it later (an absent triage status on a STRIDE Threat means nobody
  has triaged it).'
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
mixins:
- ThreatRecord
slots:
- stride_category
- control_evidence
- status_rule
slot_usage:
  source:
    name: source
    description: 'Always scan: the scanner writes every STRIDE Threat. Optional, because
      threat-model.json does not carry it.'
  applies_to:
    name: applies_to
    required: true
  stride_category:
    name: stride_category
    required: true
  threat_status:
    name: threat_status
    required: true
  produced_by_rules:
    name: produced_by_rules
    description: The scanner rules that produced this Threat. The first is the STRIDE
      table row that made the category apply to the element (for example stride/v3/process).
      When the status is mitigated or open, the second is the status rule that set
      it (for example stride/v3/process/S).
rules:
- preconditions:
    slot_conditions:
      source:
        name: source
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string: scan
  description: The scanner writes every STRIDE Threat, so a source, when set, is scan.

```
</details>

### Induced

<details>
```yaml
name: Threat
description: 'One STRIDE category applied to one diagram element, with the status
  the scanner rules gave it. A Threat exists for every category that applies to the
  element, so a Threat does not mean a threat is present: status unknown means the
  scanner found no evidence either way. The status is mitigated or open only when
  code evidence set it, and no evidence never sets open. The name is the scanner''s
  (ElementThreat) and the CLI''s (threat-model.json); a Threat is the result of applying
  the STRIDE table and its status rules to one element. The scanner never writes triage_status;
  a person sets it later (an absent triage status on a STRIDE Threat means nobody
  has triaged it).'
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
mixins:
- ThreatRecord
slot_usage:
  source:
    name: source
    description: 'Always scan: the scanner writes every STRIDE Threat. Optional, because
      threat-model.json does not carry it.'
  applies_to:
    name: applies_to
    required: true
  stride_category:
    name: stride_category
    required: true
  threat_status:
    name: threat_status
    required: true
  produced_by_rules:
    name: produced_by_rules
    description: The scanner rules that produced this Threat. The first is the STRIDE
      table row that made the category apply to the element (for example stride/v3/process).
      When the status is mitigated or open, the second is the status rule that set
      it (for example stride/v3/process/S).
attributes:
  stride_category:
    name: stride_category
    description: The STRIDE category of this threat. Not the same as stride_categories,
      which lists the categories that apply to an element.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    range: StrideCategory
    required: true
  control_evidence:
    name: control_evidence
    description: The code lines that set the status. Empty when the status is unknown.
      The scanner keeps at most six lines.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    - LinddunThreat
    - Control
    range: ControlEvidence
    multivalued: true
    inlined: true
    inlined_as_list: true
  status_rule:
    name: status_rule
    description: The status rule that set a mitigated or open status. Absent when
      the status is unknown. It is also one of the produced_by_rules.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    range: Rule
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - ThreatRecord
    range: string
    required: true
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
    owner: Threat
    domain_of:
    - ThreatRecord
    range: Dfd3Shape
  threat_status:
    name: threat_status
    description: 'The status the rules gave this threat: unknown, or mitigated or
      open when evidence set it. Shared by STRIDE and LINDDUN threats.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - ThreatRecord
    range: ThreatStatus
    required: true
  triage_status:
    name: triage_status
    description: 'Where the threat is in triage: proposed until a person confirms
      it, accepts the risk, or marks it not applicable or a false positive. Shared
      by STRIDE and LINDDUN threats; separate from threat_status, which rules and
      evidence set.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - ThreatRecord
    range: ThreatTriageStatus
  source:
    name: source
    description: 'Always scan: the scanner writes every STRIDE Threat. Optional, because
      threat-model.json does not carry it.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: FactSource
    required: false
  reviewer:
    name: reviewer
    description: The person who set the triage status. Must be a person, not an agent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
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
    owner: Threat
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
    owner: Threat
    domain_of:
    - ThreatRecord
    range: Control
    multivalued: true
  fact_id:
    name: fact_id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - ScanFact
    range: string
  identity_key:
    name: identity_key
    description: The fact's identity key, stable across scans of the same code.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - ScanFact
    - Answer
    range: string
  confidence:
    name: confidence
    description: How sure the scanner is of this edge, from 0 to 1.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Inside
    - ScanFact
    range: float
    minimum_value: 0
    maximum_value: 1
  evidence_channel:
    name: evidence_channel
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - SourceRegion
    - ScanFact
    range: EvidenceChannel
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced this entity (prov:wasGeneratedBy): a
      ScanRun, CloudObservation, DerivationRun, AgentSession (including InferenceRun),
      InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: Threat
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  was_derived_from:
    name: was_derived_from
    description: The entities this one was derived from, such as the source regions
      that are a fact's evidence.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasDerivedFrom
    owner: Threat
    domain_of:
    - ScanFact
    - PillarAssessment
    - ProposedAnswer
    range: ProvenanceEntity
    multivalued: true
  produced_by_rules:
    name: produced_by_rules
    description: The scanner rules that produced this Threat. The first is the STRIDE
      table row that made the category apply to the element (for example stride/v3/process).
      When the status is mitigated or open, the second is the status rule that set
      it (for example stride/v3/process/S).
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: Threat
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - RiskFactorRating
    - Question
    range: Rule
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Threat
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
    owner: Threat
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
        value_presence: PRESENT
  postconditions:
    slot_conditions:
      source:
        name: source
        equals_string: scan
  description: The scanner writes every STRIDE Threat, so a source, when set, is scan.

```
</details></div>