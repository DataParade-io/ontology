---
search:
  boost: 5.0
---

# Slot: property_path 


_Path of the property on the element, for example flow.privacy.dataCategories or flow.security.encryption._



<div data-search-exclude markdown="1">



URI: [dp:property_path](https://w3id.org/dataparade/ontology/property_path)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [PropertyEvidence](PropertyEvidence.md) | One diagram property that is evidence for a threat status: the property path ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [PropertyEvidence](PropertyEvidence.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:property_path |
| native | dp:property_path |




## LinkML Source

<details>
```yaml
name: property_path
description: Path of the property on the element, for example flow.privacy.dataCategories
  or flow.security.encryption.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- PropertyEvidence
range: string
required: true

```
</details></div>