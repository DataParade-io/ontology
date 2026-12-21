---
search:
  boost: 10.0
---

# Class: InfrastructureNode 


_Supporting infrastructure (load balancer, DNS, firewall, …)._



<div data-search-exclude markdown="1">



URI: [dp:InfrastructureNode](https://w3id.org/dataparade/ontology/InfrastructureNode)





```mermaid
 classDiagram
    class InfrastructureNode
    click InfrastructureNode href "../InfrastructureNode/"
      Evidenced <|-- InfrastructureNode
        click Evidenced href "../Evidenced/"
      NamedThing <|-- InfrastructureNode
        click NamedThing href "../NamedThing/"
      
      InfrastructureNode : asserted_by
        
          
    
        
        
        InfrastructureNode --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      InfrastructureNode : description
        
      InfrastructureNode : environment
        
          
    
        
        
        InfrastructureNode --> "0..1" Environment : environment
        click Environment href "../Environment/"
    

        
      InfrastructureNode : exposes
        
          
    
        
        
        InfrastructureNode --> "*" NamedThing : exposes
        click NamedThing href "../NamedThing/"
    

        
      InfrastructureNode : finding_refs
        
          
    
        
        
        InfrastructureNode --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      InfrastructureNode : id
        
      InfrastructureNode : infrastructure_kind
        
          
    
        
        
        InfrastructureNode --> "0..1" InfrastructureNodeKind : infrastructure_kind
        click InfrastructureNodeKind href "../InfrastructureNodeKind/"
    

        
      InfrastructureNode : name
        
      InfrastructureNode : routes_to
        
          
    
        
        
        InfrastructureNode --> "*" NamedThing : routes_to
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **InfrastructureNode** [ [Evidenced](Evidenced.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [infrastructure_kind](infrastructure_kind.md) | 0..1 <br/> [InfrastructureNodeKind](InfrastructureNodeKind.md) |  | direct |
| [exposes](exposes.md) | * <br/> [NamedThing](NamedThing.md) | Endpoints or nodes this infrastructure makes reachable | direct |
| [routes_to](routes_to.md) | * <br/> [NamedThing](NamedThing.md) | Where this infrastructure forwards traffic | direct |
| [environment](environment.md) | 0..1 <br/> [Environment](Environment.md) | Environment this node or instance belongs to | direct |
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
| self | dp:InfrastructureNode |
| native | dp:InfrastructureNode |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: InfrastructureNode
description: Supporting infrastructure (load balancer, DNS, firewall, …).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
slots:
- infrastructure_kind
- exposes
- routes_to
- environment

```
</details>

### Induced

<details>
```yaml
name: InfrastructureNode
description: Supporting infrastructure (load balancer, DNS, firewall, …).
from_schema: https://w3id.org/dataparade/ontology
is_a: NamedThing
mixins:
- Evidenced
attributes:
  infrastructure_kind:
    name: infrastructure_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InfrastructureNode
    domain_of:
    - InfrastructureNode
    range: InfrastructureNodeKind
  exposes:
    name: exposes
    description: Endpoints or nodes this infrastructure makes reachable.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InfrastructureNode
    domain_of:
    - InfrastructureNode
    range: NamedThing
    multivalued: true
  routes_to:
    name: routes_to
    description: Where this infrastructure forwards traffic.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InfrastructureNode
    domain_of:
    - InfrastructureNode
    range: NamedThing
    multivalued: true
  environment:
    name: environment
    description: Environment this node or instance belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InfrastructureNode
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
    owner: InfrastructureNode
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
    owner: InfrastructureNode
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true
  id:
    name: id
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    identifier: true
    owner: InfrastructureNode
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
    owner: InfrastructureNode
    domain_of:
    - NamedThing
    - Control
    range: string
  description:
    name: description
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: InfrastructureNode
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