---
search:
  boost: 10.0
---

# Class: SoftwareAgent 


_Software that ran an activity, such as dataparade-cli, AI inference or a coding agent over MCP._



<div data-search-exclude markdown="1">



URI: [prov:SoftwareAgent](http://www.w3.org/ns/prov#SoftwareAgent)





```mermaid
 classDiagram
    class SoftwareAgent
    click SoftwareAgent href "../SoftwareAgent/"
      SoftwareAgent : cli_version
        
      SoftwareAgent : id
        
      SoftwareAgent : label
        
      SoftwareAgent : scanner_commit
        
      SoftwareAgent : scanner_version
        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Class URI | [prov:SoftwareAgent](http://www.w3.org/ns/prov#SoftwareAgent) |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |
| [cli_version](cli_version.md) | 0..1 <br/> [String](String.md) |  | direct |
| [scanner_version](scanner_version.md) | 0..1 <br/> [String](String.md) |  | direct |
| [scanner_commit](scanner_commit.md) | 0..1 <br/> [String](String.md) |  | direct |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:SoftwareAgent |
| native | dp:SoftwareAgent |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SoftwareAgent
description: Software that ran an activity, such as dataparade-cli, AI inference or
  a coding agent over MCP.
from_schema: https://w3id.org/dataparade/ontology
slots:
- id
- label
- cli_version
- scanner_version
- scanner_commit
class_uri: prov:SoftwareAgent

```
</details>

### Induced

<details>
```yaml
name: SoftwareAgent
description: Software that ran an activity, such as dataparade-cli, AI inference or
  a coding agent over MCP.
from_schema: https://w3id.org/dataparade/ontology
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: SoftwareAgent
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
    owner: SoftwareAgent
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
  cli_version:
    name: cli_version
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SoftwareAgent
    domain_of:
    - SoftwareAgent
    range: string
  scanner_version:
    name: scanner_version
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SoftwareAgent
    domain_of:
    - SoftwareAgent
    range: string
  scanner_commit:
    name: scanner_commit
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SoftwareAgent
    domain_of:
    - SoftwareAgent
    range: string
class_uri: prov:SoftwareAgent

```
</details></div>