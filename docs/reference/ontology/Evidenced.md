---
search:
  boost: 10.0
---

# Class: Evidenced 


_Optional citation of supporting evidence. Graph facts cite Fact (sourced assertions). Security-event facts may cite Finding (OCSF-ish). The two are not synonyms — do not collapse Fact into Finding._



<div data-search-exclude markdown="1">


* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [dp:Evidenced](https://w3id.org/dataparade/ontology/Evidenced)





```mermaid
 classDiagram
    class Evidenced
    click Evidenced href "../Evidenced/"
      Evidenced <|-- Association
        click Association href "../Association/"
      Evidenced <|-- System
        click System href "../System/"
      Evidenced <|-- Actor
        click Actor href "../Actor/"
      Evidenced <|-- ExternalSystem
        click ExternalSystem href "../ExternalSystem/"
      Evidenced <|-- Container
        click Container href "../Container/"
      Evidenced <|-- Component
        click Component href "../Component/"
      Evidenced <|-- Scope
        click Scope href "../Scope/"
      Evidenced <|-- DeploymentNode
        click DeploymentNode href "../DeploymentNode/"
      Evidenced <|-- InfrastructureNode
        click InfrastructureNode href "../InfrastructureNode/"
      Evidenced <|-- Instance
        click Instance href "../Instance/"
      Evidenced <|-- Boundary
        click Boundary href "../Boundary/"
      Evidenced <|-- Dpia
        click Dpia href "../Dpia/"
      Evidenced <|-- Control
        click Control href "../Control/"
      
      Evidenced : asserted_by
        
          
    
        
        
        Evidenced --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Evidenced : finding_refs
        
          
    
        
        
        Evidenced --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | direct |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |
| [Association](Association.md) | Reified edge |
| [System](System.md) | A software system |
| [Actor](Actor.md) | Person, role, or persona that interacts with systems |
| [ExternalSystem](ExternalSystem.md) | A system outside the in-scope boundary (C4 "external system") |
| [Container](Container.md) | An application or data store inside a System (C4 container) |
| [Component](Component.md) | Logical building block inside a Container |
| [Scope](Scope.md) | Enterprise, organization, or department grouping for landscape diagrams |
| [DeploymentNode](DeploymentNode.md) | Nestable runtime node (physical, VM, Kubernetes, pod, execution environment) |
| [InfrastructureNode](InfrastructureNode.md) | Supporting infrastructure (load balancer, DNS, firewall, …) |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |
| [Boundary](Boundary.md) | A boundary across which the level of trust changes (for example "user's brows... |
| [Dpia](Dpia.md) | A data protection impact assessment (GDPR Art |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |














## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Evidenced |
| native | dp:Evidenced |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Evidenced
description: Optional citation of supporting evidence. Graph facts cite Fact (sourced
  assertions). Security-event facts may cite Finding (OCSF-ish). The two are not synonyms
  — do not collapse Fact into Finding.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
mixin: true
slots:
- asserted_by
- finding_refs

```
</details>

### Induced

<details>
```yaml
name: Evidenced
description: Optional citation of supporting evidence. Graph facts cite Fact (sourced
  assertions). Security-event facts may cite Finding (OCSF-ish). The two are not synonyms
  — do not collapse Fact into Finding.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
mixin: true
attributes:
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Evidenced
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
    owner: Evidenced
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true

```
</details></div>