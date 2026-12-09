---
search:
  boost: 10.0
---

# Class: Inside 


_Source (an element or a Boundary) is inside the target Boundary. Each element has one inside edge, to its innermost boundary. Nesting of boundaries is permitted._



<div data-search-exclude markdown="1">



URI: [dp:Inside](https://w3id.org/dataparade/ontology/Inside)





```mermaid
 classDiagram
    class Inside
    click Inside href "../Inside/"
      Association <|-- Inside
        click Association href "../Association/"
      
      Inside : asserted_by
        
          
    
        
        
        Inside --> "*" Discovery : asserted_by
        click Discovery href "../Discovery/"
    

        
      Inside : confidence
        
      Inside : evidence
        
          
    
        
        
        Inside --> "*" BoundaryEvidence : evidence
        click BoundaryEvidence href "../BoundaryEvidence/"
    

        
      Inside : finding_refs
        
          
    
        
        
        Inside --> "*" Finding : finding_refs
        click Finding href "../Finding/"
    

        
      Inside : source
        
          
    
        
        
        Inside --> "1" NamedThing : source
        click NamedThing href "../NamedThing/"
    

        
      Inside : target
        
          
    
        
        
        Inside --> "1" Boundary : target
        click Boundary href "../Boundary/"
    

        
      
```





## Inheritance
* [Association](Association.md) [ [Evidenced](Evidenced.md)]
    * **Inside**


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [confidence](confidence.md) | 0..1 <br/> [Float](Float.md) | How sure the scanner is of this edge, from 0 to 1 | direct |
| [evidence](evidence.md) | * <br/> [BoundaryEvidence](BoundaryEvidence.md) | Evidence for this edge (file path, package, deployment config, section) | direct |
| [source](source.md) | 1 <br/> [NamedThing](NamedThing.md) | Origin of a reified association (Association | [Association](Association.md) |
| [target](target.md) | 1 <br/> [Boundary](Boundary.md) | Destination of a reified association | [Association](Association.md) |
| [asserted_by](asserted_by.md) | * <br/> [Discovery](Discovery.md) | Discoveries that assert this graph fact | [Evidenced](Evidenced.md) |
| [finding_refs](finding_refs.md) | * <br/> [Finding](Finding.md) | Security-event Findings (OCSF-ish) that support this node or edge | [Evidenced](Evidenced.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Boundary](Boundary.md) | [inside](inside.md) | range | [Inside](Inside.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:Inside |
| native | dp:Inside |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Inside
description: Source (an element or a Boundary) is inside the target Boundary. Each
  element has one inside edge, to its innermost boundary. Nesting of boundaries is
  permitted.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
slots:
- confidence
- evidence
slot_usage:
  source:
    name: source
    range: NamedThing
  target:
    name: target
    range: Boundary

```
</details>

### Induced

<details>
```yaml
name: Inside
description: Source (an element or a Boundary) is inside the target Boundary. Each
  element has one inside edge, to its innermost boundary. Nesting of boundaries is
  permitted.
from_schema: https://w3id.org/dataparade/ontology
is_a: Association
slot_usage:
  source:
    name: source
    range: NamedThing
  target:
    name: target
    range: Boundary
attributes:
  confidence:
    name: confidence
    description: How sure the scanner is of this edge, from 0 to 1.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Inside
    domain_of:
    - Inside
    - ScanFact
    range: float
    minimum_value: 0
    maximum_value: 1
  evidence:
    name: evidence
    description: Evidence for this edge (file path, package, deployment config, section).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Inside
    domain_of:
    - Inside
    range: BoundaryEvidence
    multivalued: true
    inlined: true
    inlined_as_list: true
  source:
    name: source
    description: Origin of a reified association (Association.source / target endpoints).
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Inside
    domain_of:
    - Association
    - Discovery
    - DataFlowFact
    range: NamedThing
    required: true
  target:
    name: target
    description: Destination of a reified association.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: Inside
    domain_of:
    - Association
    - DataFlowFact
    range: Boundary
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
    owner: Inside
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
    owner: Inside
    domain_of:
    - Evidenced
    range: Finding
    multivalued: true

```
</details></div>