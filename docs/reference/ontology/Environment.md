---
search:
  boost: 10.0
---

# Class: Environment 


_Named deploy environment (production, staging, development, …)._



<div data-search-exclude markdown="1">



URI: [dp:Environment](https://w3id.org/dataparade/ontology/Environment)





```mermaid
 classDiagram
    class Environment
    click Environment href "../Environment/"
      NamedThing <|-- Environment
        click NamedThing href "../NamedThing/"
      
      Environment : description
        
      Environment : id
        
      Environment : name
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Environment**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [DeploymentNode](DeploymentNode.md) | [environment](environment.md) | range | [Environment](Environment.md) |
| [InfrastructureNode](InfrastructureNode.md) | [environment](environment.md) | range | [Environment](Environment.md) |
| [Instance](Instance.md) | [environment](environment.md) | range | [Environment](Environment.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Environment |
| native | dp:Environment |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Environment
description: Named deploy environment (production, staging, development, …).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing

```
</details>

### Induced

<details>
```yaml
name: Environment
description: Named deploy environment (production, staging, development, …).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Environment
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
    owner: Environment
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Environment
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