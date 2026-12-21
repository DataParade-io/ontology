---
search:
  boost: 10.0
---

# Class: FrameworkMapping 


_A reference from a control to one criterion of an external framework: the framework, the criterion's own id, and how the two relate. Ids only; the frameworks' criteria text belongs to their publishers. A rule per framework checks the shape of the id._



<div data-search-exclude markdown="1">



URI: [dp:FrameworkMapping](https://w3id.org/dataparade/ontology/FrameworkMapping)





```mermaid
 classDiagram
    class FrameworkMapping
    click FrameworkMapping href "../FrameworkMapping/"
      FrameworkMapping : criterion
        
      FrameworkMapping : framework
        
          
    
        
        
        FrameworkMapping --> "1" ControlFramework : framework
        click ControlFramework href "../ControlFramework/"
    

        
      FrameworkMapping : mapping_relation
        
          
    
        
        
        FrameworkMapping --> "0..1" MappingRelation : mapping_relation
        click MappingRelation href "../MappingRelation/"
    

        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [framework](framework.md) | 1 <br/> [ControlFramework](ControlFramework.md) | The external framework of the criterion | direct |
| [criterion](criterion.md) | 1 <br/> [String](String.md) | The criterion's id in its framework, for example PR | direct |
| [mapping_relation](mapping_relation.md) | 0..1 <br/> [MappingRelation](MappingRelation.md) | How the control relates to the criterion | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Control](Control.md) | [framework_mappings](framework_mappings.md) | range | [FrameworkMapping](FrameworkMapping.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'framework': {'equals_string': 'soc2_tsc_2017'}}``` |```{'criterion': {'pattern': '^(CC[1-9]|A1|C1|PI1|P[1-8])(\\.[0-9]+)?$'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'framework': {'equals_string': 'aws_well_architected_security'}}``` |```{'criterion': {'pattern': '^SEC(0[1-9]|1[01])(-BP[0-9]{2})?$'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'framework': {'equals_string': 'iso_27001_2022_annex_a'}}``` |```{'criterion': {'pattern': '^A\\.[5-8](\\.[0-9]{1,2})?$'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'framework': {'equals_string': 'nist_csf_2_0'}}``` |```{'criterion': {'pattern': '^(GV|ID|PR|DE|RS|RC)(\\.[A-Z]{2}(-[0-9]{2})?)?$'}}``` | |



### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'framework': {'equals_string': 'nist_privacy_framework_1_1'}}``` |```{'criterion': {'pattern': '^(ID|GV|CT|CM|PR)\\.[A-Z]{2}-P[1-9][0-9]?$'}}``` | |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:FrameworkMapping |
| native | dp:FrameworkMapping |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FrameworkMapping
description: 'A reference from a control to one criterion of an external framework:
  the framework, the criterion''s own id, and how the two relate. Ids only; the frameworks''
  criteria text belongs to their publishers. A rule per framework checks the shape
  of the id.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- framework
- criterion
- mapping_relation
slot_usage:
  framework:
    name: framework
    required: true
  criterion:
    name: criterion
    required: true
rules:
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: soc2_tsc_2017
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(CC[1-9]|A1|C1|PI1|P[1-8])(\.[0-9]+)?$
  description: A SOC 2 criterion id is a series id (CC1 to CC9, A1, C1, PI1, P1 to
    P8), optionally with a criterion number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: aws_well_architected_security
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^SEC(0[1-9]|1[01])(-BP[0-9]{2})?$
  description: A Well-Architected security id is a question id (SEC01 to SEC11), optionally
    with a best practice number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: iso_27001_2022_annex_a
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^A\.[5-8](\.[0-9]{1,2})?$
  description: An ISO/IEC 27001:2022 Annex A id is A.5 to A.8, optionally with a control
    number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: nist_csf_2_0
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(GV|ID|PR|DE|RS|RC)(\.[A-Z]{2}(-[0-9]{2})?)?$
  description: A NIST CSF 2.0 id is a function, category or subcategory id, for example
    PR, PR.DS or PR.DS-01.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: nist_privacy_framework_1_1
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(ID|GV|CT|CM|PR)\.[A-Z]{2}-P[1-9][0-9]?$
  description: A NIST Privacy Framework 1.1 id is a subcategory id, for example ID.IM-P1,
    CT.DM-P10 or PR.DS-P1.

```
</details>

### Induced

<details>
```yaml
name: FrameworkMapping
description: 'A reference from a control to one criterion of an external framework:
  the framework, the criterion''s own id, and how the two relate. Ids only; the frameworks''
  criteria text belongs to their publishers. A rule per framework checks the shape
  of the id.'
from_schema: https://w3id.org/dataparade/ontology
slot_usage:
  framework:
    name: framework
    required: true
  criterion:
    name: criterion
    required: true
attributes:
  framework:
    name: framework
    description: The external framework of the criterion.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: FrameworkMapping
    domain_of:
    - FrameworkMapping
    range: ControlFramework
    required: true
  criterion:
    name: criterion
    description: The criterion's id in its framework, for example PR.DS-P1, CC6.1,
      SEC08 or A.8.24. Ids only, never the framework's text.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: FrameworkMapping
    domain_of:
    - FrameworkMapping
    range: string
    required: true
  mapping_relation:
    name: mapping_relation
    description: How the control relates to the criterion. Absent means related.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    ifabsent: string(related)
    owner: FrameworkMapping
    domain_of:
    - FrameworkMapping
    range: MappingRelation
rules:
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: soc2_tsc_2017
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(CC[1-9]|A1|C1|PI1|P[1-8])(\.[0-9]+)?$
  description: A SOC 2 criterion id is a series id (CC1 to CC9, A1, C1, PI1, P1 to
    P8), optionally with a criterion number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: aws_well_architected_security
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^SEC(0[1-9]|1[01])(-BP[0-9]{2})?$
  description: A Well-Architected security id is a question id (SEC01 to SEC11), optionally
    with a best practice number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: iso_27001_2022_annex_a
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^A\.[5-8](\.[0-9]{1,2})?$
  description: An ISO/IEC 27001:2022 Annex A id is A.5 to A.8, optionally with a control
    number.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: nist_csf_2_0
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(GV|ID|PR|DE|RS|RC)(\.[A-Z]{2}(-[0-9]{2})?)?$
  description: A NIST CSF 2.0 id is a function, category or subcategory id, for example
    PR, PR.DS or PR.DS-01.
- preconditions:
    slot_conditions:
      framework:
        name: framework
        equals_string: nist_privacy_framework_1_1
  postconditions:
    slot_conditions:
      criterion:
        name: criterion
        pattern: ^(ID|GV|CT|CM|PR)\.[A-Z]{2}-P[1-9][0-9]?$
  description: A NIST Privacy Framework 1.1 id is a subcategory id, for example ID.IM-P1,
    CT.DM-P10 or PR.DS-P1.

```
</details></div>