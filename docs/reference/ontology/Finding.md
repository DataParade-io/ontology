---
search:
  boost: 10.0
---

# Class: Finding 


_Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security Lake, etc.). Distinct from Fact (sourced graph-fact assertions). Do not use Finding as a synonym for scanner output or interview answers._



<div data-search-exclude markdown="1">



URI: [dp:Finding](https://w3id.org/dataparade/ontology/Finding)





```mermaid
 classDiagram
    class Finding
    click Finding href "../Finding/"
      NamedThing <|-- Finding
        click NamedThing href "../NamedThing/"
      
      Finding : description
        
      Finding : id
        
      Finding : location
        
      Finding : name
        
      Finding : ocsf_category
        
      Finding : ocsf_class_uid
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Finding**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [location](location.md) | 0..1 <br/> [String](String.md) | Optional file, span, resource, or event locator | direct |
| [ocsf_class_uid](ocsf_class_uid.md) | 0..1 <br/> [String](String.md) | Optional OCSF class_uid or equivalent class identifier | direct |
| [ocsf_category](ocsf_category.md) | 0..1 <br/> [String](String.md) | Optional OCSF category name or uid | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Evidenced](Evidenced.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Association](Association.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [System](System.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Actor](Actor.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [ExternalSystem](ExternalSystem.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Container](Container.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Component](Component.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Scope](Scope.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [DeploymentNode](DeploymentNode.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [InfrastructureNode](InfrastructureNode.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Instance](Instance.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Boundary](Boundary.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Inside](Inside.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Dpia](Dpia.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [SendsDataTo](SendsDataTo.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |
| [Control](Control.md) | [finding_refs](finding_refs.md) | range | [Finding](Finding.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Finding |
| native | dp:Finding |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Finding
description: Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security
  Lake, etc.). Distinct from Fact (sourced graph-fact assertions). Do not use Finding
  as a synonym for scanner output or interview answers.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
slots:
- location
- ocsf_class_uid
- ocsf_category

```
</details>

### Induced

<details>
```yaml
name: Finding
description: Security-event record, OCSF-shaped or OCSF-compatible (GuardDuty, Security
  Lake, etc.). Distinct from Fact (sourced graph-fact assertions). Do not use Finding
  as a synonym for scanner output or interview answers.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
attributes:
  location:
    name: location
    description: Optional file, span, resource, or event locator.
    from_schema: https://w3id.org/dataparade/ontology
    related_mappings:
    - prov:atLocation
    rank: 1000
    owner: Finding
    domain_of:
    - Fact
    - Finding
    range: string
  ocsf_class_uid:
    name: ocsf_class_uid
    description: Optional OCSF class_uid or equivalent class identifier.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Finding
    domain_of:
    - Finding
    range: string
  ocsf_category:
    name: ocsf_category
    description: Optional OCSF category name or uid.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Finding
    domain_of:
    - Finding
    range: string
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Finding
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
    owner: Finding
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Finding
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