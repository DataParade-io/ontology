---
search:
  boost: 10.0
---

# Class: SendsDataTo 


_Data/privacy flow from source to target. data_categories and purpose are vocabulary terms, not free text._



<div data-search-exclude markdown="1">



URI: [dp:SendsDataTo](https://w3id.org/dataparade/ontology/SendsDataTo)





```mermaid
 classDiagram
    class SendsDataTo
    click SendsDataTo href "../SendsDataTo/"
      Association <|-- SendsDataTo
        click Association href "../Association/"
      
      SendsDataTo : asserted_by
        
          
    
        
        
        SendsDataTo --> "*" Discovery : asserted_by
        click Discovery href "../Discovery/"
    

        
      SendsDataTo : data_categories
        
          
    
        
        
        SendsDataTo --> "*" DataCategory : data_categories
        click DataCategory href "../DataCategory/"
    

        
      SendsDataTo : finding_refs
        
          
    
        
        
        SendsDataTo --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      SendsDataTo : purpose
        
          
    
        
        
        SendsDataTo --> "0..1" Purpose : purpose
        click Purpose href "../Purpose/"
    

        
      SendsDataTo : source
        
          
    
        
        
        SendsDataTo --> "1" NamedThing : source
        click NamedThing href "../NamedThing/"
    

        
      SendsDataTo : target
        
          
    
        
        
        SendsDataTo --> "1" NamedThing : target
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* [Association](Association.md) [ [Evidenced](Evidenced.md)]
    * **SendsDataTo**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [data_categories](data_categories.md) | * <br/> [DataCategory](DataCategory.md) | Kinds of data on this flow | direct |
| [purpose](purpose.md) | 0..1 <br/> [Purpose](Purpose.md) | Why this flow exists | direct |
| [source](source.md) | 1 <br/> [NamedThing](NamedThing.md) | Sender | [Association](Association.md) |
| [target](target.md) | 1 <br/> [NamedThing](NamedThing.md) | Receiver | [Association](Association.md) |
| [asserted_by](asserted_by.md) | * <br/> [Discovery](Discovery.md) | Discoveries that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:SendsDataTo |
| native | dp:SendsDataTo |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SendsDataTo
description: Data/privacy flow from source to target. data_categories and purpose
  are vocabulary terms, not free text.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
slots:
- data_categories
- purpose
slot_usage:
  source:
    name: source
    description: Sender.
  target:
    name: target
    description: Receiver.

```
</details>

### Induced

<details>
```yaml
name: SendsDataTo
description: Data/privacy flow from source to target. data_categories and purpose
  are vocabulary terms, not free text.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
slot_usage:
  source:
    name: source
    description: Sender.
  target:
    name: target
    description: Receiver.
attributes:
  data_categories:
    name: data_categories
    description: Kinds of data on this flow.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - SendsDataTo
    range: DataCategory
    multivalued: true
  purpose:
    name: purpose
    description: Why this flow exists. Use unspecified rather than omitting the slot
      when unknown.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - SendsDataTo
    range: Purpose
  source:
    name: source
    description: Sender.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Association
    - Discovery
    - DataFlowFact
    range: NamedThing
    required: true
  target:
    name: target
    description: Receiver.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Association
    - DataFlowFact
    range: NamedThing
    required: true
  asserted_by:
    name: asserted_by
    description: Discoveries that assert this graph fact. Filter by Discovery.source
      (scan, cloud, interview). Replaces evidenced_by (0.1). In W3C PROV the graph
      fact prov:wasDerivedFrom each Discovery.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Evidenced
    range: Discovery
    multivalued: true
  finding_refs:
    name: finding_refs
    description: Security-event Findings (OCSF-ish) that support this node or edge.
      Not a substitute for asserted_by / Discovery.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: SendsDataTo
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true

```
</details></div>