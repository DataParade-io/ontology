---
search:
  boost: 10.0
---

# Class: PropertyEvidence 


_One diagram property that is evidence for a threat status: the property path and the value it had, for example flow.security.encryption = none. It is the evidence a LINDDUN rule cites, as ControlEvidence is the code line a STRIDE rule cites._



<div data-search-exclude markdown="1">



URI: [dp:PropertyEvidence](https://w3id.org/dataparade/ontology/PropertyEvidence)





```mermaid
 classDiagram
    class PropertyEvidence
    click PropertyEvidence href "../PropertyEvidence/"
      PropertyEvidence : property_path
        
      PropertyEvidence : property_value
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [property_path](property_path.md) | 1 <br/> [String](String.md) | Path of the property on the element, for example flow | direct |
| [property_value](property_value.md) | 0..1 <br/> [String](String.md) | The value the property had when the rule ran, written as text, for example no... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [LinddunThreat](LinddunThreat.md) | [property_evidence](property_evidence.md) | range | [PropertyEvidence](PropertyEvidence.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:PropertyEvidence |
| native | dp:PropertyEvidence |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: PropertyEvidence
description: 'One diagram property that is evidence for a threat status: the property
  path and the value it had, for example flow.security.encryption = none. It is the
  evidence a LINDDUN rule cites, as ControlEvidence is the code line a STRIDE rule
  cites.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- property_path
- property_value

```
</details>

### Induced

<details>
```yaml
name: PropertyEvidence
description: 'One diagram property that is evidence for a threat status: the property
  path and the value it had, for example flow.security.encryption = none. It is the
  evidence a LINDDUN rule cites, as ControlEvidence is the code line a STRIDE rule
  cites.'
from_schema: https://w3id.org/dataparade/ontology
attributes:
  property_path:
    name: property_path
    description: Path of the property on the element, for example flow.privacy.dataCategories
      or flow.security.encryption.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PropertyEvidence
    domain_of:
    - PropertyEvidence
    range: string
    required: true
  property_value:
    name: property_value
    description: The value the property had when the rule ran, written as text, for
      example none or health_data.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: PropertyEvidence
    domain_of:
    - PropertyEvidence
    range: string

```
</details></div>