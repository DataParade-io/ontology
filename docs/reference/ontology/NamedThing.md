---
search:
  boost: 10.0
---

# Class: NamedThing 


_Identifiable node in the architecture or privacy graph._



<div data-search-exclude markdown="1">


* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [dp:NamedThing](https://w3id.org/dataparade/ontology/NamedThing)





```mermaid
 classDiagram
    class NamedThing
    click NamedThing href "../NamedThing/"
      NamedThing <|-- Fact
        click Fact href "../Fact/"
      NamedThing <|-- Finding
        click Finding href "../Finding/"
      NamedThing <|-- System
        click System href "../System/"
      NamedThing <|-- Actor
        click Actor href "../Actor/"
      NamedThing <|-- ExternalSystem
        click ExternalSystem href "../ExternalSystem/"
      NamedThing <|-- Container
        click Container href "../Container/"
      NamedThing <|-- Component
        click Component href "../Component/"
      NamedThing <|-- Scope
        click Scope href "../Scope/"
      NamedThing <|-- Environment
        click Environment href "../Environment/"
      NamedThing <|-- DeploymentNode
        click DeploymentNode href "../DeploymentNode/"
      NamedThing <|-- InfrastructureNode
        click InfrastructureNode href "../InfrastructureNode/"
      NamedThing <|-- Instance
        click Instance href "../Instance/"
      NamedThing <|-- Boundary
        click Boundary href "../Boundary/"
      
      NamedThing : description
        
      NamedThing : id
        
      NamedThing : name
        
      
```





## Inheritance
* **NamedThing**
    * [Fact](Fact.md)
    * [Finding](Finding.md)
    * [System](System.md) [ [Evidenced](Evidenced.md)]
    * [Actor](Actor.md) [ [Evidenced](Evidenced.md)]
    * [ExternalSystem](ExternalSystem.md) [ [Evidenced](Evidenced.md)]
    * [Container](Container.md) [ [Evidenced](Evidenced.md)]
    * [Component](Component.md) [ [Evidenced](Evidenced.md)]
    * [Scope](Scope.md) [ [Evidenced](Evidenced.md)]
    * [Environment](Environment.md)
    * [DeploymentNode](DeploymentNode.md) [ [Evidenced](Evidenced.md)]
    * [InfrastructureNode](InfrastructureNode.md) [ [Evidenced](Evidenced.md)]
    * [Instance](Instance.md) [ [Evidenced](Evidenced.md)]
    * [Boundary](Boundary.md) [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Association](Association.md) | [source](source.md) | range | [NamedThing](NamedThing.md) |
| [Association](Association.md) | [target](target.md) | range | [NamedThing](NamedThing.md) |
| [System](System.md) | [interacts_with](interacts_with.md) | range | [NamedThing](NamedThing.md) |
| [System](System.md) | [uses](uses.md) | range | [NamedThing](NamedThing.md) |
| [Actor](Actor.md) | [interacts_with](interacts_with.md) | range | [NamedThing](NamedThing.md) |
| [Actor](Actor.md) | [uses](uses.md) | range | [NamedThing](NamedThing.md) |
| [ExternalSystem](ExternalSystem.md) | [interacts_with](interacts_with.md) | range | [NamedThing](NamedThing.md) |
| [ExternalSystem](ExternalSystem.md) | [uses](uses.md) | range | [NamedThing](NamedThing.md) |
| [Container](Container.md) | [interacts_with](interacts_with.md) | range | [NamedThing](NamedThing.md) |
| [Container](Container.md) | [uses](uses.md) | range | [NamedThing](NamedThing.md) |
| [Component](Component.md) | [interacts_with](interacts_with.md) | range | [NamedThing](NamedThing.md) |
| [Component](Component.md) | [uses](uses.md) | range | [NamedThing](NamedThing.md) |
| [InfrastructureNode](InfrastructureNode.md) | [exposes](exposes.md) | range | [NamedThing](NamedThing.md) |
| [InfrastructureNode](InfrastructureNode.md) | [routes_to](routes_to.md) | range | [NamedThing](NamedThing.md) |
| [Inside](Inside.md) | [source](source.md) | range | [NamedThing](NamedThing.md) |
| [SendsDataTo](SendsDataTo.md) | [source](source.md) | range | [NamedThing](NamedThing.md) |
| [SendsDataTo](SendsDataTo.md) | [target](target.md) | range | [NamedThing](NamedThing.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:NamedThing |
| native | dp:NamedThing |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: NamedThing
description: Identifiable node in the architecture or privacy graph.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
slots:
- id
- name
- description

```
</details>

### Induced

<details>
```yaml
name: NamedThing
description: Identifiable node in the architecture or privacy graph.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
attributes:
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: NamedThing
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
    owner: NamedThing
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: NamedThing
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