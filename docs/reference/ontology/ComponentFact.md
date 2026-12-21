---
search:
  boost: 10.0
---

# Class: ComponentFact 


_A component (asset, actor or third party) the scanner found._



<div data-search-exclude markdown="1">



URI: [dp:ComponentFact](https://w3id.org/dataparade/ontology/ComponentFact)





```mermaid
 classDiagram
    class ComponentFact
    click ComponentFact href "../ComponentFact/"
      ScanFact <|-- ComponentFact
        click ScanFact href "../ScanFact/"
      
      ComponentFact : component_type
        
      ComponentFact : confidence
        
      ComponentFact : evidence_channel
        
          
    
        
        
        ComponentFact --> "0..1" EvidenceChannel : evidence_channel
        click EvidenceChannel href "../EvidenceChannel/"
    

        
      ComponentFact : fact_id
        
      ComponentFact : id
        
      ComponentFact : identity_key
        
      ComponentFact : label
        
      ComponentFact : produced_by_rules
        
          
    
        
        
        ComponentFact --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      ComponentFact : sub_type
        
      ComponentFact : was_derived_from
        
          
    
        
        
        ComponentFact --> "*" ProvenanceEntity : was_derived_from
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      ComponentFact : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * [ScanFact](ScanFact.md)
        * **ComponentFact**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [component_type](component_type.md) | 0..1 <br/> [String](String.md) |  | direct |
| [sub_type](sub_type.md) | 0..1 <br/> [String](String.md) |  | direct |
| [fact_id](fact_id.md) | 0..1 <br/> [String](String.md) |  | [ScanFact](ScanFact.md) |
| [identity_key](identity_key.md) | 0..1 <br/> [String](String.md) | The fact's identity key, stable across scans of the same code | [ScanFact](ScanFact.md) |
| [confidence](confidence.md) | 0..1 <br/> [Float](Float.md) | How sure the scanner is of this edge, from 0 to 1 | [ScanFact](ScanFact.md) |
| [evidence_channel](evidence_channel.md) | 0..1 <br/> [EvidenceChannel](EvidenceChannel.md) |  | [ScanFact](ScanFact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | [ScanFact](ScanFact.md) |
| [was_derived_from](was_derived_from.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) | The entities this one was derived from, such as the source regions that are a... | [ScanFact](ScanFact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The scanner rules that produced this fact | [ScanFact](ScanFact.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ThreatRecord](ThreatRecord.md) | [applies_to](applies_to.md) | any_of[range] | [ComponentFact](ComponentFact.md) |
| [Threat](Threat.md) | [applies_to](applies_to.md) | any_of[range] | [ComponentFact](ComponentFact.md) |
| [LinddunThreat](LinddunThreat.md) | [applies_to](applies_to.md) | any_of[range] | [ComponentFact](ComponentFact.md) |
| [DataFlowFact](DataFlowFact.md) | [source](source.md) | range | [ComponentFact](ComponentFact.md) |
| [DataFlowFact](DataFlowFact.md) | [target](target.md) | range | [ComponentFact](ComponentFact.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ComponentFact |
| native | dp:ComponentFact |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ComponentFact
description: A component (asset, actor or third party) the scanner found.
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
slots:
- component_type
- sub_type

```
</details>

### Induced

<details>
```yaml
name: ComponentFact
description: A component (asset, actor or third party) the scanner found.
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
attributes:
  component_type:
    name: component_type
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ComponentFact
    domain_of:
    - ComponentFact
    range: string
  sub_type:
    name: sub_type
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ComponentFact
    domain_of:
    - ComponentFact
    range: string
  fact_id:
    name: fact_id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ComponentFact
    domain_of:
    - ScanFact
    range: string
  identity_key:
    name: identity_key
    description: The fact's identity key, stable across scans of the same code.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ComponentFact
    domain_of:
    - ScanFact
    - Answer
    range: string
  confidence:
    name: confidence
    description: How sure the scanner is of this edge, from 0 to 1.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ComponentFact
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
    owner: ComponentFact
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
    owner: ComponentFact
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
    owner: ComponentFact
    domain_of:
    - ScanFact
    - PillarAssessment
    - ProposedAnswer
    range: ProvenanceEntity
    multivalued: true
  produced_by_rules:
    name: produced_by_rules
    description: The scanner rules that produced this fact. Optional and multivalued,
      because facts with the same identity_key found by several rules are merged into
      one fact. The catalog hash on the ScanRun stays the plan for the whole run;
      this slot adds the rule-level plan. In W3C PROV this is the prov:hadPlan of
      the qualified association of the ScanRun that generated the fact, given as a
      direct link on the fact. It is a shortcut, so the slot maps with broad_mappings
      and does not use prov:hadPlan as slot_uri (that property has prov:Association
      as its domain).
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: ComponentFact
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
    owner: ComponentFact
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
    owner: ComponentFact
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

```
</details></div>