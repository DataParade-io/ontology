---
search:
  boost: 10.0
---

# Class: ThreatRecord 


_The pattern STRIDE and LINDDUN threat records share: applies_to, element_shape, threat_status, triage_status, source, and reviewer and reviewed_at for the person who triaged it. Each record class adds its category slot and its evidence. A threat record exists for every category that applies, so it does not mean a threat is present: status unknown means no evidence either way, and no evidence never sets open. threat_status is what rules and evidence say; triage_status is what a person decided. Severity comes from the OWASP risk rating (RiskRating, DATAP-916); mitigation notes and the other triage fields of the LINDDUN PRD are not in the schema yet._



<div data-search-exclude markdown="1">



URI: [dp:ThreatRecord](https://w3id.org/dataparade/ontology/ThreatRecord)





```mermaid
 classDiagram
    class ThreatRecord
    click ThreatRecord href "../ThreatRecord/"
      ThreatRecord <|-- Threat
        click Threat href "../Threat/"
      ThreatRecord <|-- LinddunThreat
        click LinddunThreat href "../LinddunThreat/"
      
      ThreatRecord : applies_to
        
      ThreatRecord : element_shape
        
          
    
        
        
        ThreatRecord --> "0..1" Dfd3Shape : element_shape
        click Dfd3Shape href "../Dfd3Shape/"
    

        
      ThreatRecord : mitigated_by
        
          
    
        
        
        ThreatRecord --> "*" Control : mitigated_by
        click Control href "../Control/"
    

        
      ThreatRecord : reviewed_at
        
      ThreatRecord : reviewer
        
      ThreatRecord : source
        
          
    
        
        
        ThreatRecord --> "0..1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      ThreatRecord : threat_status
        
          
    
        
        
        ThreatRecord --> "0..1" ThreatStatus : threat_status
        click ThreatStatus href "../ThreatStatus/"
    

        
      ThreatRecord : triage_status
        
          
    
        
        
        ThreatRecord --> "0..1" ThreatTriageStatus : triage_status
        click ThreatTriageStatus href "../ThreatTriageStatus/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [applies_to](applies_to.md) | 0..1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[ComponentFact](ComponentFact.md)&nbsp;or&nbsp;<br />[DataFlowFact](DataFlowFact.md) | The component or data flow this threat is about | direct |
| [element_shape](element_shape.md) | 0..1 <br/> [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape of the element, as the STRIDE table or the LINDDUN mapping tab... | direct |
| [threat_status](threat_status.md) | 0..1 <br/> [ThreatStatus](ThreatStatus.md) | The status the rules gave this threat: unknown, or mitigated or open when evi... | direct |
| [triage_status](triage_status.md) | 0..1 <br/> [ThreatTriageStatus](ThreatTriageStatus.md) | Where the threat is in triage: proposed until a person confirms it, accepts t... | direct |
| [source](source.md) | 0..1 <br/> [FactSource](FactSource.md) | The kind of activity that produced this threat record (FactSource), as on a F... | direct |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who set the triage status | direct |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer set the triage status (paired with reviewer) | direct |
| [mitigated_by](mitigated_by.md) | * <br/> [Control](Control.md) | The controls that mitigate this threat, by id | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |














## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ThreatRecord |
| native | dp:ThreatRecord |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ThreatRecord
description: 'The pattern STRIDE and LINDDUN threat records share: applies_to, element_shape,
  threat_status, triage_status, source, and reviewer and reviewed_at for the person
  who triaged it. Each record class adds its category slot and its evidence. A threat
  record exists for every category that applies, so it does not mean a threat is present:
  status unknown means no evidence either way, and no evidence never sets open. threat_status
  is what rules and evidence say; triage_status is what a person decided. Severity
  comes from the OWASP risk rating (RiskRating, DATAP-916); mitigation notes and the
  other triage fields of the LINDDUN PRD are not in the schema yet.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slots:
- applies_to
- element_shape
- threat_status
- triage_status
- source
- reviewer
- reviewed_at
- mitigated_by
slot_usage:
  reviewer:
    name: reviewer
    description: The person who set the triage status. Must be a person, not an agent.
  reviewed_at:
    name: reviewed_at
    description: When reviewer set the triage status (paired with reviewer).
  source:
    name: source
    description: The kind of activity that produced this threat record (FactSource),
      as on a Fact. Immutable once written.
    range: FactSource
    required: false

```
</details>

### Induced

<details>
```yaml
name: ThreatRecord
description: 'The pattern STRIDE and LINDDUN threat records share: applies_to, element_shape,
  threat_status, triage_status, source, and reviewer and reviewed_at for the person
  who triaged it. Each record class adds its category slot and its evidence. A threat
  record exists for every category that applies, so it does not mean a threat is present:
  status unknown means no evidence either way, and no evidence never sets open. threat_status
  is what rules and evidence say; triage_status is what a person decided. Severity
  comes from the OWASP risk rating (RiskRating, DATAP-916); mitigation notes and the
  other triage fields of the LINDDUN PRD are not in the schema yet.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slot_usage:
  reviewer:
    name: reviewer
    description: The person who set the triage status. Must be a person, not an agent.
  reviewed_at:
    name: reviewed_at
    description: When reviewer set the triage status (paired with reviewer).
  source:
    name: source
    description: The kind of activity that produced this threat record (FactSource),
      as on a Fact. Immutable once written.
    range: FactSource
    required: false
attributes:
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ThreatRecord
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
    owner: ThreatRecord
    domain_of:
    - ThreatRecord
    range: Dfd3Shape
  threat_status:
    name: threat_status
    description: 'The status the rules gave this threat: unknown, or mitigated or
      open when evidence set it. Shared by STRIDE and LINDDUN threats.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ThreatRecord
    domain_of:
    - ThreatRecord
    range: ThreatStatus
  triage_status:
    name: triage_status
    description: 'Where the threat is in triage: proposed until a person confirms
      it, accepts the risk, or marks it not applicable or a false positive. Shared
      by STRIDE and LINDDUN threats; separate from threat_status, which rules and
      evidence set.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ThreatRecord
    domain_of:
    - ThreatRecord
    range: ThreatTriageStatus
  source:
    name: source
    description: The kind of activity that produced this threat record (FactSource),
      as on a Fact. Immutable once written.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ThreatRecord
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
    owner: ThreatRecord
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
    owner: ThreatRecord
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
    owner: ThreatRecord
    domain_of:
    - ThreatRecord
    range: Control
    multivalued: true

```
</details></div>