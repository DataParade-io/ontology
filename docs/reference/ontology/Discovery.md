---
search:
  boost: 0.5
---

# Class: Discovery  <span style="color: red;"><strong> (DEPRECATED) </strong></span> 


_Former name of Fact. Use Fact._



<div data-search-exclude markdown="1">



URI: [dp:Discovery](https://w3id.org/dataparade/ontology/Discovery)





```mermaid
 classDiagram
    class Discovery
    click Discovery href "../Discovery/"
      Fact <|-- Discovery
        click Fact href "../Fact/"
      
      Discovery : asserted_at
        
      Discovery : asserted_slot
        
      Discovery : asserted_value
        
      Discovery : asserts
        
      Discovery : brief_sha
        
      Discovery : description
        
      Discovery : id
        
      Discovery : location
        
      Discovery : name
        
      Discovery : produced_by_rules
        
          
    
        
        
        Discovery --> "*" Rule : produced_by_rules
        click Rule href "../Rule/"
    

        
      Discovery : provenance_method
        
          
    
        
        
        Discovery --> "0..1" ProvenanceMethod : provenance_method
        click ProvenanceMethod href "../ProvenanceMethod/"
    

        
      Discovery : raw_evidence_ref
        
      Discovery : reviewed_at
        
      Discovery : reviewer
        
      Discovery : skill_sha
        
      Discovery : source
        
          
    
        
        
        Discovery --> "1" FactSource : source
        click FactSource href "../FactSource/"
    

        
      Discovery : supersedes
        
          
    
        
        
        Discovery --> "0..1" Fact : supersedes
        click Fact href "../Fact/"
    

        
      Discovery : was_generated_by
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Fact](Fact.md)
        * **Discovery**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [source](source.md) | 1 <br/> [FactSource](FactSource.md) | Immutable after create | [Fact](Fact.md) |
| [asserted_at](asserted_at.md) | 1 <br/> [Datetime](Datetime.md) | When the assertion was made or observed | [Fact](Fact.md) |
| [asserts](asserts.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | URI of the graph entity or association instance this Fact asserts (e | [Fact](Fact.md) |
| [asserted_slot](asserted_slot.md) | 0..1 <br/> [String](String.md) | Which attribute on asserts is being set (e | [Fact](Fact.md) |
| [asserted_value](asserted_value.md) | 0..1 <br/> [String](String.md) | Ontology-shaped value for asserted_slot (enum token, JSON-encoded enum list, ... | [Fact](Fact.md) |
| [location](location.md) | 0..1 <br/> [String](String.md) | Optional file, span, resource, or event locator | [Fact](Fact.md) |
| [raw_evidence_ref](raw_evidence_ref.md) | 0..1 <br/> [String](String.md) | Pointer to unedited transcript, notes, API dump, or the agent's cited code lo... | [Fact](Fact.md) |
| [reviewer](reviewer.md) | 0..1 <br/> [String](String.md) | The person who confirmed the Fact: who approved landing an interview- or agen... | [Fact](Fact.md) |
| [reviewed_at](reviewed_at.md) | 0..1 <br/> [Datetime](Datetime.md) | When reviewer approved the land (paired with reviewer) | [Fact](Fact.md) |
| [brief_sha](brief_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the brief pin when asserted under an interview skill/brief | [Fact](Fact.md) |
| [skill_sha](skill_sha.md) | 0..1 <br/> [String](String.md) | Full SHA of the skill contract when asserted under an interview | [Fact](Fact.md) |
| [supersedes](supersedes.md) | 0..1 <br/> [Fact](Fact.md) | Prior Fact this assertion replaces | [Fact](Fact.md) |
| [was_generated_by](was_generated_by.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | The activity that produced this entity (prov:wasGeneratedBy): a ScanRun, Clou... | [Fact](Fact.md) |
| [provenance_method](provenance_method.md) | 0..1 <br/> [ProvenanceMethod](ProvenanceMethod.md) | How the value is known: read_from_code, inferred, ambiguous, name_matched or ... | [Fact](Fact.md) |
| [produced_by_rules](produced_by_rules.md) | * <br/> [Rule](Rule.md) | The rules that fired to produce this Fact, as on a ScanFact (DATAP-1009): for... | [Fact](Fact.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Discovery |
| native | dp:Discovery |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Discovery
description: Former name of Fact. Use Fact.
deprecated: Renamed to Fact in 0.9.0. Kept so instances typed dp:Discovery stay valid.
  Will be removed in a future major version.
from_schema: https://w3id.org/dataparade/ontology
deprecated_element_has_exact_replacement: Fact
is_a: Fact

```
</details>

### Induced

<details>
```yaml
name: Discovery
description: Former name of Fact. Use Fact.
deprecated: Renamed to Fact in 0.9.0. Kept so instances typed dp:Discovery stay valid.
  Will be removed in a future major version.
from_schema: https://w3id.org/dataparade/ontology
deprecated_element_has_exact_replacement: Fact
is_a: Fact
attributes:
  source:
    name: source
    description: Immutable after create. Never retcon source (e.g. interview → scan).
      Corrections use a new Fact with supersedes.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: FactSource
    required: true
  asserted_at:
    name: asserted_at
    description: When the assertion was made or observed.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - prov:generatedAtTime
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    range: datetime
    required: true
  asserts:
    name: asserts
    description: URI of the graph entity or association instance this Fact asserts
      (e.g. Actor, System, SendsDataTo edge object).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - DpiaSlot
    - PillarAssessment
    - Question
    - ProposedAnswer
    range: uriorcurie
    required: true
  asserted_slot:
    name: asserted_slot
    description: Which attribute on asserts is being set (e.g. actor_kind, data_categories,
      purpose, in_scope). Omit when the Fact asserts entity existence only.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - Question
    range: string
  asserted_value:
    name: asserted_value
    description: Ontology-shaped value for asserted_slot (enum token, JSON-encoded
      enum list, or approved text per slot rules).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    range: string
  location:
    name: location
    description: Optional file, span, resource, or event locator.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:atLocation
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - Finding
    range: string
  raw_evidence_ref:
    name: raw_evidence_ref
    description: Pointer to unedited transcript, notes, API dump, or the agent's cited
      code locations. Required for interview-sourced Facts that land in living KB;
      recommended for scan, cloud and agent. Not mapper-only JSON.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:hadPrimarySource
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - PillarAssessment
    range: string
  reviewer:
    name: reviewer
    description: 'The person who confirmed the Fact: who approved landing an interview-
      or agent-sourced Fact, who set the value of a review-sourced Fact, or who confirmed
      a Fact whose provenance_method is confirmed_by_person. Must be a person, not
      a model, coding agent or automated rubric pass.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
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
    owner: Discovery
    domain_of:
    - Fact
    - ThreatRecord
    - PillarAssessment
    - RiskFactorRating
    - ProposedAnswer
    range: datetime
  brief_sha:
    name: brief_sha
    description: Full SHA of the brief pin when asserted under an interview skill/brief.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - InterviewBrief
    range: string
  skill_sha:
    name: skill_sha
    description: Full SHA of the skill contract when asserted under an interview.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    - InterviewSkill
    range: string
  supersedes:
    name: supersedes
    description: Prior Fact this assertion replaces. Use for audit; no silent overwrite
      or source retcon.
    from_schema: https://w3id.org/dataparade/ontology
    exact_mappings:
    - prov:wasRevisionOf
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    range: Fact
  was_generated_by:
    name: was_generated_by
    description: 'The activity that produced this entity (prov:wasGeneratedBy): a
      ScanRun, CloudObservation, DerivationRun, AgentSession (including InferenceRun),
      InterviewSession or ReviewSession (provenance.yaml).'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasGeneratedBy
    owner: Discovery
    domain_of:
    - Fact
    - LinddunThreat
    - ScanFact
    - PillarAssessment
    - RiskRating
    - ProposedAnswer
    range: uriorcurie
  provenance_method:
    name: provenance_method
    description: 'How the value is known: read_from_code, inferred, ambiguous, name_matched
      or confirmed_by_person (DATAP-1059). Optional. Source says who or what produced
      the Fact; method says how sure we are of each step that supports it. Not specific
      to Fact, so other records can reuse it.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - Fact
    range: ProvenanceMethod
  produced_by_rules:
    name: produced_by_rules
    description: 'The rules that fired to produce this Fact, as on a ScanFact (DATAP-1009):
      for example the scanner rule that read the value, or the rule that matched a
      name. Each resolves to a Rule with its reason.'
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:hadPlan
    rank: 1000
    owner: Discovery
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
    owner: Discovery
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
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Discovery
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string

```
</details></div>