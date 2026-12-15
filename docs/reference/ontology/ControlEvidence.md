---
search:
  boost: 10.0
---

# Class: ControlEvidence 


_One line of code that is evidence for a threat status: a control that mitigates the threat or a flaw that weakens a control. It is the evidence the scanner writes in a threat, with the control id, the file and the line. Whether the control mitigates or weakens is a property of the control in the scanner rule pack, and the scanner does not write it in the evidence._



<div data-search-exclude markdown="1">



URI: [dp:ControlEvidence](https://w3id.org/dataparade/ontology/ControlEvidence)





```mermaid
 classDiagram
    class ControlEvidence
    click ControlEvidence href "../ControlEvidence/"
      ControlEvidence : control_id
        
      ControlEvidence : file_path
        
      ControlEvidence : line
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [control_id](control_id.md) | 0..1 <br/> [String](String.md) | The id of the control the line shows, for example tls or plaintext_http | direct |
| [file_path](file_path.md) | 0..1 <br/> [String](String.md) |  | direct |
| [line](line.md) | 0..1 <br/> [Integer](Integer.md) | Line number in the file, counted from 1 | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Threat](Threat.md) | [control_evidence](control_evidence.md) | range | [ControlEvidence](ControlEvidence.md) |
| [LinddunThreat](LinddunThreat.md) | [control_evidence](control_evidence.md) | range | [ControlEvidence](ControlEvidence.md) |
| [Control](Control.md) | [control_evidence](control_evidence.md) | range | [ControlEvidence](ControlEvidence.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ControlEvidence |
| native | dp:ControlEvidence |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ControlEvidence
description: 'One line of code that is evidence for a threat status: a control that
  mitigates the threat or a flaw that weakens a control. It is the evidence the scanner
  writes in a threat, with the control id, the file and the line. Whether the control
  mitigates or weakens is a property of the control in the scanner rule pack, and
  the scanner does not write it in the evidence.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- control_id
- file_path
- line

```
</details>

### Induced

<details>
```yaml
name: ControlEvidence
description: 'One line of code that is evidence for a threat status: a control that
  mitigates the threat or a flaw that weakens a control. It is the evidence the scanner
  writes in a threat, with the control id, the file and the line. Whether the control
  mitigates or weakens is a property of the control in the scanner rule pack, and
  the scanner does not write it in the evidence.'
from_schema: https://w3id.org/dataparade/ontology
attributes:
  control_id:
    name: control_id
    description: 'The id of the control the line shows, for example tls or plaintext_http.
      For authentication evidence the id is auth: followed by the kind, for example
      auth:signed_request.'
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ControlEvidence
    domain_of:
    - ControlEvidence
    - Mitigation
    range: string
  file_path:
    name: file_path
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ControlEvidence
    domain_of:
    - ControlEvidence
    - SourceRegion
    range: string
  line:
    name: line
    description: Line number in the file, counted from 1.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ControlEvidence
    domain_of:
    - ControlEvidence
    range: integer

```
</details></div>