---
search:
  boost: 10.0
---

# Class: Mitigation 


_One measure that addresses DPIA risks (Art. 35(7)(d)): what it is, its kind, the control it implements when one applies, and the threat records it mitigates._



<div data-search-exclude markdown="1">



URI: [dp:Mitigation](https://w3id.org/dataparade/ontology/Mitigation)





```mermaid
 classDiagram
    class Mitigation
    click Mitigation href "../Mitigation/"
      Mitigation : control_id
        
      Mitigation : description
        
      Mitigation : measure_type
        
          
    
        
        
        Mitigation --> "0..1" MeasureType : measure_type
        click MeasureType href "../MeasureType/"
    

        
      Mitigation : mitigates
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [description](description.md) | 1 <br/> [String](String.md) | What the measure is, in a sentence, for example "Email addresses are hashed b... | direct |
| [measure_type](measure_type.md) | 0..1 <br/> [MeasureType](MeasureType.md) | Whether the measure is technical, organisational, legal or physical | direct |
| [control_id](control_id.md) | 0..1 <br/> [String](String.md) | The control the measure implements, for example tls | direct |
| [mitigates](mitigates.md) | * <br/> [Uriorcurie](Uriorcurie.md) | The ids of the threat records (LINDDUN or STRIDE) this measure mitigates | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dpia](Dpia.md) | [mitigations](mitigations.md) | range | [Mitigation](Mitigation.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Mitigation |
| native | dp:Mitigation |
| close | dpv:RiskMitigationMeasure |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Mitigation
description: 'One measure that addresses DPIA risks (Art. 35(7)(d)): what it is, its
  kind, the control it implements when one applies, and the threat records it mitigates.'
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:RiskMitigationMeasure
slots:
- description
- measure_type
- control_id
- mitigates
slot_usage:
  description:
    name: description
    description: What the measure is, in a sentence, for example "Email addresses
      are hashed before they reach Mailer."
    required: true
  control_id:
    name: control_id
    description: The control the measure implements, for example tls. The same ids
      as ControlEvidence.control_id; the shared control vocabulary (DATAP-1065) will
      name them.

```
</details>

### Induced

<details>
```yaml
name: Mitigation
description: 'One measure that addresses DPIA risks (Art. 35(7)(d)): what it is, its
  kind, the control it implements when one applies, and the threat records it mitigates.'
from_schema: https://w3id.org/dataparade/ontology
close_mappings:
- dpv:RiskMitigationMeasure
slot_usage:
  description:
    name: description
    description: What the measure is, in a sentence, for example "Email addresses
      are hashed before they reach Mailer."
    required: true
  control_id:
    name: control_id
    description: The control the measure implements, for example tls. The same ids
      as ControlEvidence.control_id; the shared control vocabulary (DATAP-1065) will
      name them.
attributes:
  description:
    name: description
    description: What the measure is, in a sentence, for example "Email addresses
      are hashed before they reach Mailer."
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Mitigation
    domain_of:
    - NamedThing
    - Mitigation
    - Control
    - SlotTemplate
    - WellArchitectedPractice
    - PillarAssessment
    range: string
    required: true
  measure_type:
    name: measure_type
    description: Whether the measure is technical, organisational, legal or physical.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Mitigation
    domain_of:
    - Mitigation
    range: MeasureType
  control_id:
    name: control_id
    description: The control the measure implements, for example tls. The same ids
      as ControlEvidence.control_id; the shared control vocabulary (DATAP-1065) will
      name them.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Mitigation
    domain_of:
    - ControlEvidence
    - Mitigation
    range: string
  mitigates:
    name: mitigates
    description: The ids of the threat records (LINDDUN or STRIDE) this measure mitigates.
      Ids for the reason given on risks.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - dpv:mitigatesRisk
    rank: 1000
    owner: Mitigation
    domain_of:
    - Mitigation
    range: uriorcurie
    multivalued: true

```
</details></div>