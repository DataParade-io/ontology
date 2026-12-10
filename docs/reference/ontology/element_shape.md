---
search:
  boost: 5.0
---

# Slot: element_shape 


_The DFD3 shape of the element, as the STRIDE table sees it. For a threat the value is external_entity, process, data_store or data_flow; the table has no row for a boundary. This is frameworkElementKind in threat-model.json._



<div data-search-exclude markdown="1">



URI: [dp:element_shape](https://w3id.org/dataparade/ontology/element_shape)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Threat](Threat.md) | One STRIDE category applied to one diagram element, with the status the scann... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Dfd3Shape](Dfd3Shape.md) |
| Domain Of | [Threat](Threat.md) |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:element_shape |
| native | dp:element_shape |




## LinkML Source

<details>
```yaml
name: element_shape
description: The DFD3 shape of the element, as the STRIDE table sees it. For a threat
  the value is external_entity, process, data_store or data_flow; the table has no
  row for a boundary. This is frameworkElementKind in threat-model.json.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Threat
range: Dfd3Shape

```
</details></div>