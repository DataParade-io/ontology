---
search:
  boost: 10.0
---

# Class: PersonAgent 


_A person who gave or confirmed an answer. Never a model or an automated pass._



<div data-search-exclude markdown="1">



URI: [prov:Person](http://www.w3.org/ns/prov#Person)





```mermaid
 classDiagram
    class PersonAgent
    click PersonAgent href "../PersonAgent/"
      PersonAgent : id
        
      PersonAgent : label
        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Class URI | [prov:Person](http://www.w3.org/ns/prov#Person) |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [label](label.md) | 0..1 <br/> [String](String.md) |  | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Answer](Answer.md) | [was_attributed_to](was_attributed_to.md) | range | [PersonAgent](PersonAgent.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | prov:Person |
| native | dp:PersonAgent |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PersonAgent
description: A person who gave or confirmed an answer. Never a model or an automated
  pass.
from_schema: https://w3id.org/dataparade/ontology
slots:
- id
- label
class_uri: prov:Person

```
</details>

### Induced

<details>
```yaml
name: PersonAgent
description: A person who gave or confirmed an answer. Never a model or an automated
  pass.
from_schema: https://w3id.org/dataparade/ontology
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: PersonAgent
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
    owner: PersonAgent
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
class_uri: prov:Person

```
</details></div>