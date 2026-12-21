---
search:
  boost: 10.0
---

# Class: Instance 


_A deployed occurrence of a System or Container in an Environment._



<div data-search-exclude markdown="1">



URI: [dp:Instance](https://w3id.org/dataparade/ontology/Instance)





```mermaid
 classDiagram
    class Instance
    click Instance href "../Instance/"
      Evidenced <|-- Instance
        click Evidenced href "../Evidenced/"
      NamedThing <|-- Instance
        click NamedThing href "../NamedThing/"
      
      Instance : asserted_by
        
          
    
        
        
        Instance --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Instance : deployed_on
        
          
    
        
        
        Instance --> "0..1" DeploymentNode : deployed_on
        click DeploymentNode href "../DeploymentNode/"
    

        
      Instance : description
        
      Instance : environment
        
          
    
        
        
        Instance --> "0..1" Environment : environment
        click Environment href "../Environment/"
    

        
      Instance : finding_refs
        
          
    
        
        
        Instance --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Instance : id
        
      Instance : instantiates
        
      Instance : name
        
      Instance : runs_on
        
          
    
        
        
        Instance --> "0..1" DeploymentNode : runs_on
        click DeploymentNode href "../DeploymentNode/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Instance** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [instantiates](instantiates.md) | 0..1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[System](System.md)&nbsp;or&nbsp;<br />[Container](Container.md) | The System or Container this Instance is an occurrence of | direct |
| [environment](environment.md) | 0..1 <br/> [Environment](Environment.md) | Environment this node or instance belongs to | direct |
| [deployed_on](deployed_on.md) | 0..1 <br/> [DeploymentNode](DeploymentNode.md) | Deployment node that hosts this Instance | direct |
| [runs_on](runs_on.md) | 0..1 <br/> [DeploymentNode](DeploymentNode.md) | Alias of hosted-on when emphasizing runtime rather than placement | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Instance |
| native | dp:Instance |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Instance
description: A deployed occurrence of a System or Container in an Environment.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- instantiates
- environment
- deployed_on
- runs_on

```
</details>

### Induced

<details>
```yaml
name: Instance
description: A deployed occurrence of a System or Container in an Environment.
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  instantiates:
    name: instantiates
    description: The System or Container this Instance is an occurrence of.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Instance
    domain_of:
    - Instance
    range: string
    any_of:
    - range: System
    - range: Container
  environment:
    name: environment
    description: Environment this node or instance belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Instance
    domain_of:
    - DeploymentNode
    - InfrastructureNode
    - Instance
    range: Environment
  deployed_on:
    name: deployed_on
    description: Deployment node that hosts this Instance.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Instance
    domain_of:
    - Instance
    range: DeploymentNode
  runs_on:
    name: runs_on
    description: Alias of hosted-on when emphasizing runtime rather than placement.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Instance
    domain_of:
    - Instance
    range: DeploymentNode
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Instance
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
    owner: Instance
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: Instance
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
    owner: Instance
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Instance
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