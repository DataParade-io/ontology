---
search:
  boost: 10.0
---

# Class: Threat 


_One STRIDE category applied to one diagram element, with the status the scanner rules gave it. A Threat exists for every category that applies to the element, so a Threat does not mean a threat is present: status unknown means the scanner found no evidence either way. The status is mitigated or open only when code evidence set it, and no evidence never sets open. The name is the scanner's (ElementThreat) and the CLI's (threat-model.json); a Threat is the result of applying the STRIDE table and its status rules to one element. A status that a person sets (accepted, not applicable) is not part of this class; the scanner does not write it._



<div data-search-exclude markdown="1">



URI: [dp:Threat](https://w3id.org/dataparade/ontology/Threat)





```mermaid
 classDiagram
    class Threat
    click Threat href "../Threat/"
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
        
      Threat : produced_by_rules
        
          
    
        
        
        Threat --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      Threat : status_rule
        
          
    
        
        
        Threat --> "0..1" Rule : status_rule
        click Rule href "../Rule/"
    

        
      Threat : stride_category
        
          
    
        
        
        Threat --> "1" StrideCategory : stride_category
        click StrideCategory href "../StrideCategory/"
    

        
      Threat : threat_status
        
          
    
        
        
        Threat --> "1" ThreatStatus : threat_status
        click ThreatStatus href "../ThreatStatus/"
    

        
      Threat : was_derived_from
        
          
    
        
        
        Threat --> "*" ProvenanceEntity : was_derived_from
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      Threat : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * [ScanFact](ScanFact.md)
        * **Threat**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [applies_to](applies_to.md) | 1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[ComponentFact](ComponentFact.md)&nbsp;or&nbsp;<br />[DataFlowFact](DataFlowFact.md) | The component or data flow this threat is about | direct |
| [element_shape](element_shape.md) | 0..1 <br/> [Dfd3Shape](Dfd3Shape.md) | The DFD3 shape of the element, as the STRIDE table sees it | direct |
| [stride_category](stride_category.md) | 1 <br/> [StrideCategory](StrideCategory.md) | The STRIDE category of this threat | direct |
| [threat_status](threat_status.md) | 1 <br/> [ThreatStatus](ThreatStatus.md) | The status the scanner rules gave this threat | direct |
| [control_evidence](control_evidence.md) | * <br/> [ControlEvidence](ControlEvidence.md) | The code lines that set the status | direct |
| [status_rule](status_rule.md) | 0..1 <br/> [Rule](Rule.md) | The status rule that set a mitigated or open status | direct |
| [fact_id](fact_id.md) | 0..1 <br/> [String](String.md) |  | [ScanFact](ScanFact.md) |
| [identity_key](identity_key.md) | 0..1 <br/> [String](String.md) | The fact's identity key, stable across scans of the same code | [ScanFact](ScanFact.md) |
| [confidence](confidence.md) | 0..1 <br/> [Float](Float.md) | How sure the scanner is of this edge, from 0 to 1 | [ScanFact](ScanFact.md) |
| [evidence_channel](evidence_channel.md) | 0..1 <br/> [EvidenceChannel](EvidenceChannel.md) |  | [ScanFact](ScanFact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | [ScanFact](ScanFact.md) |
| [was_derived_from](was_derived_from.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) | The entities this one was derived from, such as the source regions that are a... | [ScanFact](ScanFact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The scanner rules that produced this Threat | [ScanFact](ScanFact.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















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
  the STRIDE table and its status rules to one element. A status that a person sets
  (accepted, not applicable) is not part of this class; the scanner does not write
  it.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
slots:
- applies_to
- element_shape
- stride_category
- threat_status
- control_evidence
- status_rule
slot_usage:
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
  the STRIDE table and its status rules to one element. A status that a person sets
  (accepted, not applicable) is not part of this class; the scanner does not write
  it.'
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
slot_usage:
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
  applies_to:
    name: applies_to
    description: The component or data flow this threat is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    range: string
    required: true
    any_of:
    - range: ComponentFact
    - range: DataFlowFact
  element_shape:
    name: element_shape
    description: The DFD3 shape of the element, as the STRIDE table sees it. For a
      threat the value is external_entity, process, data_store or data_flow; the table
      has no row for a boundary. This is frameworkElementKind in threat-model.json.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    range: Dfd3Shape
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
  threat_status:
    name: threat_status
    description: The status the scanner rules gave this threat.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Threat
    domain_of:
    - Threat
    range: ThreatStatus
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
      ScanRun, CloudObservation, InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: Threat
    domain_of:
    - Discovery
    - ScanFact
    - Answer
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
    - ScanFact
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
    range: string

```
</details></div>