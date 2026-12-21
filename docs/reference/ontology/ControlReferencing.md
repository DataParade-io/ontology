---
search:
  boost: 10.0
---

# Class: ControlReferencing 


_For anything that claims, requires or asks about controls: a policy claim (DATAP-1060), a goal and its slots, such as SOC 2 readiness or the Well-Architected security pillar (DATAP-1062, DATAP-1063). Add the mixin and the controls slot points at Control records by id. Threat records use mitigated_by instead._



<div data-search-exclude markdown="1">



URI: [dp:ControlReferencing](https://w3id.org/dataparade/ontology/ControlReferencing)





```mermaid
 classDiagram
    class ControlReferencing
    click ControlReferencing href "../ControlReferencing/"
      ControlReferencing : controls
        
          
    
        
        
        ControlReferencing --> "*" Control : controls
        click Control href "../Control/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Mixin | Yes |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [controls](controls.md) | * <br/> [Control](Control.md) | The controls this policy claim, goal or goal slot is about | direct |



## Mixin Usage

| mixed into | description |
| --- | --- |














## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:ControlReferencing |
| native | dp:ControlReferencing |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ControlReferencing
description: 'For anything that claims, requires or asks about controls: a policy
  claim (DATAP-1060), a goal and its slots, such as SOC 2 readiness or the Well-Architected
  security pillar (DATAP-1062, DATAP-1063). Add the mixin and the controls slot points
  at Control records by id. Threat records use mitigated_by instead.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
slots:
- controls

```
</details>

### Induced

<details>
```yaml
name: ControlReferencing
description: 'For anything that claims, requires or asks about controls: a policy
  claim (DATAP-1060), a goal and its slots, such as SOC 2 readiness or the Well-Architected
  security pillar (DATAP-1062, DATAP-1063). Add the mixin and the controls slot points
  at Control records by id. Threat records use mitigated_by instead.'
from_schema: https://w3id.org/dataparade/ontology
mixin: true
attributes:
  controls:
    name: controls
    description: The controls this policy claim, goal or goal slot is about.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: ControlReferencing
    domain_of:
    - ControlReferencing
    range: Control
    multivalued: true

```
</details></div>