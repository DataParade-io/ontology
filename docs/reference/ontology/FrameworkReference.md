---
search:
  boost: 10.0
---

# Class: FrameworkReference 


_One best practice or recommendation of a cloud framework that a cloud-neutral practice maps to, for example aws REL13-BP01 or azure RE:04. A reference, not a definition: the cloud's own wording and numbering can change._



<div data-search-exclude markdown="1">



URI: [dp:FrameworkReference](https://w3id.org/dataparade/ontology/FrameworkReference)





```mermaid
 classDiagram
    class FrameworkReference
    click FrameworkReference href "../FrameworkReference/"
      FrameworkReference : cloud_framework
        
          
    
        
        
        FrameworkReference --> "1" CloudFramework : cloud_framework
        click CloudFramework href "../CloudFramework/"
    

        
      FrameworkReference : reference
        
      
```




<!-- no inheritance hierarchy -->

## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [cloud_framework](cloud_framework.md) | 1 <br/> [CloudFramework](CloudFramework.md) | The cloud framework the reference belongs to | direct |
| [reference](reference.md) | 1 <br/> [String](String.md) | The framework's id for the best practice or recommendation (REL13-BP01, RE:04... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [WellArchitectedPractice](WellArchitectedPractice.md) | [framework_refs](framework_refs.md) | range | [FrameworkReference](FrameworkReference.md) |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:FrameworkReference |
| native | dp:FrameworkReference |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FrameworkReference
description: 'One best practice or recommendation of a cloud framework that a cloud-neutral
  practice maps to, for example aws REL13-BP01 or azure RE:04. A reference, not a
  definition: the cloud''s own wording and numbering can change.'
from_schema: https://w3id.org/dataparade/ontology
slots:
- cloud_framework
- reference

```
</details>

### Induced

<details>
```yaml
name: FrameworkReference
description: 'One best practice or recommendation of a cloud framework that a cloud-neutral
  practice maps to, for example aws REL13-BP01 or azure RE:04. A reference, not a
  definition: the cloud''s own wording and numbering can change.'
from_schema: https://w3id.org/dataparade/ontology
attributes:
  cloud_framework:
    name: cloud_framework
    description: The cloud framework the reference belongs to.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: FrameworkReference
    domain_of:
    - FrameworkReference
    range: CloudFramework
    required: true
  reference:
    name: reference
    description: The framework's id for the best practice or recommendation (REL13-BP01,
      RE:04), or its name when the framework has no id.
    from_schema: https://w3id.org/dataparade/ontology
    rank: 1000
    owner: FrameworkReference
    domain_of:
    - FrameworkReference
    range: string
    required: true

```
</details></div>