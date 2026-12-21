---
search:
  boost: 5.0
---

# Slot: property_evidence 


_The diagram properties that set the status or made the threat apply. Required for a LINDDUN threat whose source is derived._



<div data-search-exclude markdown="1">



URI: [dp:property_evidence](https://w3id.org/dataparade/ontology/property_evidence)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [LinddunThreat](LinddunThreat.md) | One LINDDUN privacy threat category applied to one diagram element or to the ... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [PropertyEvidence](PropertyEvidence.md) |
| Domain Of | [LinddunThreat](LinddunThreat.md) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dp:property_evidence |
| native | dp:property_evidence |




## LinkML Source

<details>
```yaml
name: property_evidence
description: The diagram properties that set the status or made the threat apply.
  Required for a LINDDUN threat whose source is derived.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- LinddunThreat
range: PropertyEvidence
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>