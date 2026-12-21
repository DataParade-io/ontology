---
search:
  boost: 10.0
---

# Class: Association 


_Reified edge. Use when the relationship carries attributes or provenance._



<div data-search-exclude markdown="1">


* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [dp:Association](https://w3id.org/dataparade/ontology/Association)





```mermaid
 classDiagram
    class Association
    click Association href "../Association/"
      Evidenced <|-- Association
        click Evidenced href "../Evidenced/"
      

      Association <|-- Inside
        click Inside href "../Inside/"
      Association <|-- SendsDataTo
        click SendsDataTo href "../SendsDataTo/"
      

      Association : asserted_by
        
          
    
        
        
        Association --> "*" Fact : asserted_by
        click Fact href "../Fact/"
    

        
      Association : finding_refs
        
          
    
        
        
        Association --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Association : source
        
          
    
        
        
        Association --> "1" NamedThing : source
        click NamedThing href "../NamedThing/"
    

        
      Association : target
        
          
    
        
        
        Association --> "1" NamedThing : target
        click NamedThing href "../NamedThing/"
    

        
      
```





## Inheritance
* **Association** [ [Evidenced](Evidenced.md)]
    * [Inside](Inside.md)
    * [SendsDataTo](SendsDataTo.md) [ [PersonalDataProcessing](PersonalDataProcessing.md)]


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [source](source.md) | 1 <br/> [NamedThing](NamedThing.md) | Origin of a reified association (Association | direct |
| [target](target.md) | 1 <br/> [NamedThing](NamedThing.md) | Destination of a reified association | direct |
| [asserted_by](asserted_by.md) | * <br/> [Fact](Fact.md) | Facts that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |















## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Association |
| native | dp:Association |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Association
description: Reified edge. Use when the relationship carries attributes or provenance.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
mixins:
- Evidenced
slots:
- source
- target

```
</details>

### Induced

<details>
```yaml
name: Association
description: Reified edge. Use when the relationship carries attributes or provenance.
from_schema: https://w3id.org/dataparade/ontology
abstract: true
mixins:
- Evidenced
attributes:
  source:
    name: source
    description: Origin of a reified association (Association.source / target endpoints).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Association
    domain_of:
    - Association
    - Fact
    - ThreatRecord
    - DataFlowFact
    - PillarAssessment
    range: NamedThing
    required: true
  target:
    name: target
    description: Destination of a reified association.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Association
    domain_of:
    - Association
    - DataFlowFact
    range: NamedThing
    required: true
  asserted_by:
    name: asserted_by
    description: Facts that assert this graph fact. Filter by Fact.source (FactSource).
      Replaces evidenced_by (0.1). In W3C PROV the graph fact prov:wasDerivedFrom
      each Fact.
    from_schema: https://w3id.org/dataparade/ontology
    broad_mappings:
    - prov:wasDerivedFrom
    rank: 1000
    owner: Association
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
    owner: Association
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true

```
</details></div>