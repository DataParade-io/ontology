---
search:
  boost: 10.0
---

# Class: InferenceRun 


_DataParade's own AI inference over the output of a scan: a model proposes values that no scanner rule produced. Informed by the ScanRun whose output it read (was_informed_by) and associated with the dataparade-ai-inference SoftwareAgent. A kind of AgentSession, so its proposals have source agent (DATAP-894's ai is a deprecated alias, decided by the lead on the owner's delegation (2026-12-15): kept so older data stays readable; new data uses `agent`)._



<div data-search-exclude markdown="1">



URI: [dp:InferenceRun](https://w3id.org/dataparade/ontology/InferenceRun)





```mermaid
 classDiagram
    class InferenceRun
    click InferenceRun href "../InferenceRun/"
      AgentSession <|-- InferenceRun
        click AgentSession href "../AgentSession/"
      
      InferenceRun : ended_at_time
        
      InferenceRun : fact_source
        
          
    
        
        
        InferenceRun --> "0..1" FactSource : fact_source
        click FactSource href "../FactSource/"
    

        
      InferenceRun : label
        
      InferenceRun : mcp_client
        
      InferenceRun : qualified_association
        
          
    
        
        
        InferenceRun --> "0..1" QualifiedAssociation : qualified_association
        click QualifiedAssociation href "../QualifiedAssociation/"
    

        
      InferenceRun : started_at_time
        
      InferenceRun : used
        
          
    
        
        
        InferenceRun --> "*" ProvenanceEntity : used
        click ProvenanceEntity href "../ProvenanceEntity/"
    

        
      InferenceRun : was_associated_with
        
      InferenceRun : was_informed_by
        
      
```





## Inheritance
* [ProvenanceActivity](ProvenanceActivity.md)
    * [AgentSession](AgentSession.md)
        * **InferenceRun**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [was_informed_by](was_informed_by.md) | * <br/> [Uriorcurie](Uriorcurie.md) | Activities whose output this activity used, such as the ScanRun an InferenceR... | direct |
| [fact_source](fact_source.md) | 0..1 <br/> [FactSource](FactSource.md) | The source of the Facts this activity generates | [AgentSession](AgentSession.md) |
| [mcp_client](mcp_client.md) | 0..1 <br/> [String](String.md) | The MCP client (assistant) that ran an AgentSession, for example its product ... | [AgentSession](AgentSession.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [started_at_time](started_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [ended_at_time](ended_at_time.md) | 0..1 <br/> [Datetime](Datetime.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [used](used.md) | * <br/> [ProvenanceEntity](ProvenanceEntity.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |
| [was_associated_with](was_associated_with.md) | * <br/> [Uriorcurie](Uriorcurie.md) | SoftwareAgent or PersonAgent | [ProvenanceActivity](ProvenanceActivity.md) |
| [qualified_association](qualified_association.md) | 0..1 <br/> [QualifiedAssociation](QualifiedAssociation.md) |  | [ProvenanceActivity](ProvenanceActivity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:InferenceRun |
| native | dp:InferenceRun |
| broad | prov:Activity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: InferenceRun
description: 'DataParade''s own AI inference over the output of a scan: a model proposes
  values that no scanner rule produced. Informed by the ScanRun whose output it read
  (was_informed_by) and associated with the dataparade-ai-inference SoftwareAgent.
  A kind of AgentSession, so its proposals have source agent (DATAP-894''s ai is a
  deprecated alias, decided by the lead on the owner''s delegation (2026-12-15): kept
  so older data stays readable; new data uses `agent`).'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: AgentSession
slots:
- was_informed_by

```
</details>

### Induced

<details>
```yaml
name: InferenceRun
description: 'DataParade''s own AI inference over the output of a scan: a model proposes
  values that no scanner rule produced. Informed by the ScanRun whose output it read
  (was_informed_by) and associated with the dataparade-ai-inference SoftwareAgent.
  A kind of AgentSession, so its proposals have source agent (DATAP-894''s ai is a
  deprecated alias, decided by the lead on the owner''s delegation (2026-12-15): kept
  so older data stays readable; new data uses `agent`).'
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Activity
is_a: AgentSession
attributes:
  was_informed_by:
    name: was_informed_by
    description: Activities whose output this activity used, such as the ScanRun an
      InferenceRun read.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasInformedBy
    owner: InferenceRun
    domain_of:
    - InferenceRun
    range: uriorcurie
    multivalued: true
  fact_source:
    name: fact_source
    description: The source of the Facts this activity generates.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InferenceRun
    domain_of:
    - ScanRun
    - CloudObservation
    - DerivationRun
    - AgentSession
    - InterviewSession
    - ReviewSession
    range: FactSource
  mcp_client:
    name: mcp_client
    description: The MCP client (assistant) that ran an AgentSession, for example
      its product name.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InferenceRun
    domain_of:
    - AgentSession
    range: string
  label:
    name: label
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: rdfs:label
    owner: InferenceRun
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
  started_at_time:
    name: started_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:startedAtTime
    owner: InferenceRun
    domain_of:
    - ProvenanceActivity
    range: datetime
  ended_at_time:
    name: ended_at_time
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:endedAtTime
    owner: InferenceRun
    domain_of:
    - ProvenanceActivity
    range: datetime
  used:
    name: used
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:used
    owner: InferenceRun
    domain_of:
    - ProvenanceActivity
    range: ProvenanceEntity
    multivalued: true
  was_associated_with:
    name: was_associated_with
    description: SoftwareAgent or PersonAgent.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:wasAssociatedWith
    owner: InferenceRun
    domain_of:
    - ProvenanceActivity
    range: uriorcurie
    multivalued: true
  qualified_association:
    name: qualified_association
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    slot_uri: prov:qualifiedAssociation
    owner: InferenceRun
    domain_of:
    - ProvenanceActivity
    range: QualifiedAssociation
    inlined: true

```
</details></div>