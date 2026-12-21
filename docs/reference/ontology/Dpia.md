---
search:
  boost: 10.0
---

# Class: Dpia 


_A data protection impact assessment (GDPR Art. 35) of the processing in assesses: its recipients, its necessity and proportionality, its risks as threat records, and the mitigations. The per-flow facts it relies on stay on the flows (PersonalDataProcessing). dpia_slots holds the status of every DPIA slot on every element the assessment covers, so a goal skill can ask only about unknown ones. The record collects facts with provenance; a person writes the assessment's conclusions._



<div data-search-exclude markdown="1">



URI: [dp:Dpia](https://w3id.org/dataparade/ontology/Dpia)





```mermaid
 classDiagram
    class Dpia
    click Dpia href "../Dpia/"
      Evidenced <|-- Dpia
        click Evidenced href "../Evidenced/"
      ProvenanceEntity <|-- Dpia
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      Dpia : asserted_by
        
          
    
        
        
        Dpia --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Dpia : assesses
        
      Dpia : dpia_slots
        
          
    
        
        
        Dpia --> "*" DpiaSlot : dpia_slots
        click DpiaSlot href "../DpiaSlot/"
    

        
      Dpia : finding_refs
        
          
    
        
        
        Dpia --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Dpia : id
        
      Dpia : label
        
      Dpia : mitigations
        
          
    
        
        
        Dpia --> "*" Mitigation : mitigations
        click Mitigation href "../Mitigation/"
    

        
      Dpia : necessity_assessment
        
          
    
        
        
        Dpia --> "0..1" NecessityAssessment : necessity_assessment
        click NecessityAssessment href "../NecessityAssessment/"
    

        
      Dpia : necessity_justification
        
      Dpia : recipients
        
          
    
        
        
        Dpia --> "*" Recipient : recipients
        click Recipient href "../Recipient/"
    

        
      Dpia : risks
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **Dpia** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [assesses](assesses.md) | 1..* <br/> [Uriorcurie](Uriorcurie.md) | URIs of what the DPIA covers: the System, or the sends_data_to edges of one p... | direct |
| [dpia_slots](dpia_slots.md) | * <br/> [DpiaSlot](DpiaSlot.md) | The status of each DPIA slot on each element the assessment covers | direct |
| [recipients](recipients.md) | * <br/> [Recipient](Recipient.md) | The recipients of the assessed personal data and their GDPR roles | direct |
| [necessity_assessment](necessity_assessment.md) | 0..1 <br/> [NecessityAssessment](NecessityAssessment.md) | The conclusion of the necessity and proportionality assessment (Art | direct |
| [necessity_justification](necessity_justification.md) | 0..1 <br/> [String](String.md) | Why the processing is, or is not, necessary and proportionate, in plain text | direct |
| [risks](risks.md) | * <br/> [Uriorcurie](Uriorcurie.md) | The risks to data subjects that the DPIA weighs, as the ids of threat records... | direct |
| [mitigations](mitigations.md) | * <br/> [Mitigation](Mitigation.md) | The measures that address the risks | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Dpia |
| native | dp:Dpia |
| close | dpv:DPIA |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Dpia
description: 'A data protection impact assessment (GDPR Art. 35) of the processing
  in assesses: its recipients, its necessity and proportionality, its risks as threat
  records, and the mitigations. The per-flow facts it relies on stay on the flows
  (PersonalDataProcessing). dpia_slots holds the status of every DPIA slot on every
  element the assessment covers, so a goal skill can ask only about unknown ones.
  The record collects facts with provenance; a person writes the assessment''s conclusions.'
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:DPIA
is_a: ProvenanceEntity
mixins:
- Evidenced
slots:
- assesses
- dpia_slots
- recipients
- necessity_assessment
- necessity_justification
- risks
- mitigations

```
</details>

### Induced

<details>
```yaml
name: Dpia
description: 'A data protection impact assessment (GDPR Art. 35) of the processing
  in assesses: its recipients, its necessity and proportionality, its risks as threat
  records, and the mitigations. The per-flow facts it relies on stay on the flows
  (PersonalDataProcessing). dpia_slots holds the status of every DPIA slot on every
  element the assessment covers, so a goal skill can ask only about unknown ones.
  The record collects facts with provenance; a person writes the assessment''s conclusions.'
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:DPIA
is_a: ProvenanceEntity
mixins:
- Evidenced
attributes:
  assesses:
    name: assesses
    description: 'URIs of what the DPIA covers: the System, or the sends_data_to edges
      of one processing operation.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: uriorcurie
    required: true
    multivalued: true
  dpia_slots:
    name: dpia_slots
    description: The status of each DPIA slot on each element the assessment covers.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: DpiaSlot
    multivalued: true
    inlined: true
    inlined_as_list: true
  recipients:
    name: recipients
    description: The recipients of the assessed personal data and their GDPR roles.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: Recipient
    multivalued: true
    inlined: true
    inlined_as_list: true
  necessity_assessment:
    name: necessity_assessment
    description: The conclusion of the necessity and proportionality assessment (Art.
      35(7)(b)).
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasNecessity
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: NecessityAssessment
  necessity_justification:
    name: necessity_justification
    description: Why the processing is, or is not, necessary and proportionate, in
      plain text.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasJustification
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: string
  risks:
    name: risks
    description: 'The risks to data subjects that the DPIA weighs, as the ids of threat
      records (ThreatRecord): LINDDUN threats for privacy, STRIDE threats for security.
      A threat''s triage_status says what a person decided about it. Ids rather than
      ThreatRecord references because the STRIDE Threat is a Fact, and Fact has no
      identifier in the resolved schema (privacy.yaml re-declares NamedThing without
      id), so a reference to it does not validate.'
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:hasRisk
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: uriorcurie
    multivalued: true
  mitigations:
    name: mitigations
    description: The measures that address the risks.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Dpia
    domain_of:
    - Dpia
    range: Mitigation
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
    owner: Dpia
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
    owner: Dpia
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Dpia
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
    owner: Dpia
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