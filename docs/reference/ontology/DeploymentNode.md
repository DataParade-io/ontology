---
search:
  boost: 10.0
---

# Class: DeploymentNode 


_Nestable runtime node (physical, VM, Kubernetes, pod, execution environment)._



<div data-search-exclude markdown="1">



URI: [dp:DeploymentNode](https://w3id.org/dataparade/ontology/DeploymentNode)





```mermaid
 classDiagram
    class DeploymentNode
    click DeploymentNode href "../DeploymentNode/"
      Evidenced <|-- DeploymentNode
        click Evidenced href "../Evidenced/"
      NamedThing <|-- DeploymentNode
        click NamedThing href "../NamedThing/"
      
      DeploymentNode : asserted_by
        
          
    
        
        
        DeploymentNode --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      DeploymentNode : contains
        
          
    
        
        
        DeploymentNode --> "*" DeploymentNode : contains
        click DeploymentNode href "../DeploymentNode/"
    

        
      DeploymentNode : description
        
      DeploymentNode : environment
        
          
    
        
        
        DeploymentNode --> "0..1" Environment : environment
        click Environment href "../Environment/"
    

        
      DeploymentNode : finding_refs
        
          
    
        
        
        DeploymentNode --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      DeploymentNode : id
        
      DeploymentNode : name
        
      DeploymentNode : node_kind
        
          
    
        
        
        DeploymentNode --> "0..1" DeploymentNodeKind : node_kind
        click DeploymentNodeKind href "../DeploymentNodeKind/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **DeploymentNode** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [node_kind](node_kind.md) | 0..1 <br/> [DeploymentNodeKind](DeploymentNodeKind.md) |  | direct |
| [contains](contains.md) | * <br/> [DeploymentNode](DeploymentNode.md) | Nested deployment nodes | direct |
| [environment](environment.md) | 0..1 <br/> [Environment](Environment.md) | Environment this node or instance belongs to | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | [NamedThing](NamedThing.md) |
| [name](name.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [DeploymentNode](DeploymentNode.md) | [contains](contains.md) | range | [DeploymentNode](DeploymentNode.md) |
| [Instance](Instance.md) | [deployed_on](deployed_on.md) | range | [DeploymentNode](DeploymentNode.md) |
| [Instance](Instance.md) | [runs_on](runs_on.md) | range | [DeploymentNode](DeploymentNode.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:DeploymentNode |
| native | dp:DeploymentNode |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: DeploymentNode
description: Nestable runtime node (physical, VM, Kubernetes, pod, execution environment).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- node_kind
- contains
- environment
slot_usage:
  contains:
    name: contains
    description: Nested deployment nodes.
    range: DeploymentNode

```
</details>

### Induced

<details>
```yaml
name: DeploymentNode
description: Nestable runtime node (physical, VM, Kubernetes, pod, execution environment).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slot_usage:
  contains:
    name: contains
    description: Nested deployment nodes.
    range: DeploymentNode
attributes:
  node_kind:
    name: node_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DeploymentNode
    domain_of:
    - DeploymentNode
    range: DeploymentNodeKind
  contains:
    name: contains
    description: Nested deployment nodes.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DeploymentNode
    domain_of:
    - System
    - Container
    - DeploymentNode
    range: DeploymentNode
    multivalued: true
  environment:
    name: environment
    description: Environment this node or instance belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DeploymentNode
    domain_of:
    - DeploymentNode
    - InfrastructureNode
    - Instance
    range: Environment
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: DeploymentNode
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
    owner: DeploymentNode
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: DeploymentNode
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
    owner: DeploymentNode
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: DeploymentNode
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