---
search:
  boost: 10.0
---

# Class: ScanConfiguration 


_The scan settings that change the output, identified by their hash._



<div data-search-exclude markdown="1">



URI: [dp:ScanConfiguration](https://w3id.org/dataparade/ontology/ScanConfiguration)





```mermaid
 classDiagram
    class ScanConfiguration
    click ScanConfiguration href "../ScanConfiguration/"
      ProvenanceEntity <|-- ScanConfiguration
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      ScanConfiguration : config_hash
        
      ScanConfiguration : id
        
      ScanConfiguration : label
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **ScanConfiguration**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [config_hash](config_hash.md) | 0..1 <br/> [String](String.md) |  | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ScanConfiguration |
| native | dp:ScanConfiguration |
| broad | prov:Entity |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ScanConfiguration
description: The scan settings that change the output, identified by their hash.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
slots:
- config_hash

```
</details>

### Induced

<details>
```yaml
name: ScanConfiguration
description: The scan settings that change the output, identified by their hash.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Entity
is_a: ProvenanceEntity
attributes:
  config_hash:
    name: config_hash
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ScanConfiguration
    domain_of:
    - ScanConfiguration
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: ScanConfiguration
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
    owner: ScanConfiguration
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