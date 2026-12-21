---
search:
  boost: 10.0
---

# Class: DataItemFact 


_A kind of data the scanner found in code, named by a W3C DPV concept, derived from its occurrences._



<div data-search-exclude markdown="1">



URI: [dp:DataItemFact](https://w3id.org/dataparade/ontology/DataItemFact)





```mermaid
 classDiagram
    class DataItemFact
    click DataItemFact href "../DataItemFact/"
      ScanFact <|-- DataItemFact
        click ScanFact href "../ScanFact/"
      
      DataItemFact : confidence
        
      DataItemFact : evidence_channel
        
          
    
        
        
        DataItemFact --> "0..1" EvidenceChannel : evidence_channel
        click EvidenceChannel href "../EvidenceChannel/"
    

        
      DataItemFact : fact_id
        
      DataItemFact : has_data
        
      DataItemFact : id
        
      DataItemFact : identity_key
        
      DataItemFact : label
        
      DataItemFact : occurrence_count
        
      DataItemFact : produced_by_rules
        
          
    
        
        
        DataItemFact --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      DataItemFact : was_derived_from
        
          
    
        
        
        DataItemFact --> "*" ProvenanceEntity : was_derived_from
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      DataItemFact : was_generated_by
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * [ScanFact](ScanFact.md)
        * **DataItemFact**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [occurrence_count](occurrence_count.md) | 0..1 <br/> [Integer](Integer.md) |  | direct |
| [has_data](has_data.md) | * <br/> [Uriorcurie](Uriorcurie.md) | W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory vo... | direct |
| [fact_id](fact_id.md) | 0..1 <br/> [String](String.md) |  | [ScanFact](ScanFact.md) |
| [identity_key](identity_key.md) | 0..1 <br/> [String](String.md) | The fact's identity key, stable across scans of the same code | [ScanFact](ScanFact.md) |
| [confidence](confidence.md) | 0..1 <br/> [Float](Float.md) | How sure the scanner is of this edge, from 0 to 1 | [ScanFact](ScanFact.md) |
| [evidence_channel](evidence_channel.md) | 0..1 <br/> [EvidenceChannel](EvidenceChannel.md) |  | [ScanFact](ScanFact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | [ScanFact](ScanFact.md) |
| [was_derived_from](was_derived_from.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) | The entities this one was derived from, such as the source regions that are a... | [ScanFact](ScanFact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The scanner rules that produced this fact | [ScanFact](ScanFact.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:DataItemFact |
| native | dp:DataItemFact |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: DataItemFact
description: A kind of data the scanner found in code, named by a W3C DPV concept,
  derived from its occurrences.
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
slots:
- occurrence_count
- has_data

```
</details>

### Induced

<details>
```yaml
name: DataItemFact
description: A kind of data the scanner found in code, named by a W3C DPV concept,
  derived from its occurrences.
from_schema: https://w3id.org/dataparade/ontology
is_a: ScanFact
attributes:
  occurrence_count:
    name: occurrence_count
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DataItemFact
    domain_of:
    - DataItemFact
    range: integer
  has_data:
    name: has_data
    description: W3C DPV concepts (prefixes dpv, pd or dpx), the values of the DataCategory
      vocabulary.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: dpv:hasData
    owner: DataItemFact
    domain_of:
    - DataFlowFact
    - DataItemFact
    - Answer
    range: uriorcurie
    multivalued: true
  fact_id:
    name: fact_id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DataItemFact
    domain_of:
    - ScanFact
    range: string
  identity_key:
    name: identity_key
    description: The fact's identity key, stable across scans of the same code.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DataItemFact
    domain_of:
    - ScanFact
    - Answer
    range: string
  confidence:
    name: confidence
    description: How sure the scanner is of this edge, from 0 to 1.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DataItemFact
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
    owner: DataItemFact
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
    owner: DataItemFact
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
    owner: DataItemFact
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
    owner: DataItemFact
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
    owner: DataItemFact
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
    owner: DataItemFact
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