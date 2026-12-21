---
search:
  boost: 10.0
---

# Class: PatternCatalog 


_The scanner's pattern catalog, identified by its hash. It is the plan a ScanRun follows._



<div data-search-exclude markdown="1">



URI: [dp:PatternCatalog](https://w3id.org/dataparade/ontology/PatternCatalog)





```mermaid
 classDiagram
    class PatternCatalog
    click PatternCatalog href "../PatternCatalog/"
      ProvenanceEntity <|-- PatternCatalog
        click ProvenanceEntity href "../ProvenanceEntity/"
      
      PatternCatalog : catalog_hash
        
      PatternCatalog : id
        
      PatternCatalog : label
        
      
```





## Inheritance
* [ProvenanceEntity](ProvenanceEntity.md)
    * **PatternCatalog**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [catalog_hash](catalog_hash.md) | 0..1 <br/> [String](String.md) |  | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | [ProvenanceEntity](ProvenanceEntity.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PatternCatalog |
| native | dp:PatternCatalog |
| broad | prov:Plan |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PatternCatalog
description: The scanner's pattern catalog, identified by its hash. It is the plan
  a ScanRun follows.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Plan
is_a: ProvenanceEntity
slots:
- catalog_hash

```
</details>

### Induced

<details>
```yaml
name: PatternCatalog
description: The scanner's pattern catalog, identified by its hash. It is the plan
  a ScanRun follows.
from_schema: https://w3id.org/dataparade/ontology
broad_mappings:
- prov:Plan
is_a: ProvenanceEntity
attributes:
  catalog_hash:
    name: catalog_hash
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PatternCatalog
    domain_of:
    - PatternCatalog
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: PatternCatalog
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
    owner: PatternCatalog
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