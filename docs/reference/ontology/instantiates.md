---
search:
  boost: 5.0
---

# Slot: instantiates 


_The System or Container this Instance is an occurrence of._



<div data-search-exclude markdown="1">



URI: [dp:instantiates](https://w3id.org/dataparade/ontology/instantiates)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Instance](Instance.md) | A deployed occurrence of a System or Container in an Environment |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md)&nbsp;or&nbsp;<br />[System](System.md)&nbsp;or&nbsp;<br />[Container](Container.md) |
| Domain Of | [Instance](Instance.md) |
<details>
<summary>Expressions & Logic</summary>
#### Any Of

Value must satisfy at least one of:
- AnonymousSlotExpression({'range': 'System'})
- AnonymousSlotExpression({'range': 'Container'})

</details>











## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:instantiates |
| native | dp:instantiates |




## LinkML Source

<details>
```yaml
name: instantiates
description: The System or Container this Instance is an occurrence of.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Instance
range: string
any_of:
- range: System
- range: Container

```
</details></div>