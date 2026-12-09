---
search:
  boost: 10.0
---

# Class: BoundaryEvidence 


_One piece of evidence for an inside edge._



<div data-search-exclude markdown="1">



URI: [dp:BoundaryEvidence](https://w3id.org/dataparade/ontology/BoundaryEvidence)





```mermaid
 classDiagram
    class BoundaryEvidence
    click BoundaryEvidence href "../BoundaryEvidence/"
      BoundaryEvidence : evidence_kind
        
          
    
        
        
        BoundaryEvidence --> "0..1" BoundaryEvidenceKind : evidence_kind
        click BoundaryEvidenceKind href "../BoundaryEvidenceKind/"
    

        
      BoundaryEvidence : evidence_ref
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [evidence_kind](evidence_kind.md) | 0..1 <br/> [BoundaryEvidenceKind](BoundaryEvidenceKind.md) |  | direct |
| [evidence_ref](evidence_ref.md) | 0..1 <br/> [String](String.md) | The file path, package name, deployment resource or section id | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Inside](Inside.md) | [evidence](evidence.md) | range | [BoundaryEvidence](BoundaryEvidence.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:BoundaryEvidence |
| native | dp:BoundaryEvidence |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: BoundaryEvidence
description: One piece of evidence for an inside edge.
from_schema: https://w3id.org/dataparade/ontology
slots:
- evidence_kind
- evidence_ref

```
</details>

### Induced

<details>
```yaml
name: BoundaryEvidence
description: One piece of evidence for an inside edge.
from_schema: https://w3id.org/dataparade/ontology
attributes:
  evidence_kind:
    name: evidence_kind
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: BoundaryEvidence
    domain_of:
    - BoundaryEvidence
    range: BoundaryEvidenceKind
  evidence_ref:
    name: evidence_ref
    description: The file path, package name, deployment resource or section id.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: BoundaryEvidence
    domain_of:
    - BoundaryEvidence
    range: string

```
</details></div>