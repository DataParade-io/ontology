---
search:
  boost: 5.0
---

# Slot: covers 


_The graph elements this control covers, for example the data stores that are encrypted at rest. Absent means the whole system._



<div data-search-exclude markdown="1">



URI: [dp:covers](https://w3id.org/dataparade/ontology/covers)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Control](Control.md) | One control of one organisation or system: what it is (control_kind, control_... |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Control](Control.md) |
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
| self | dp:covers |
| native | dp:covers |




## LinkML Source

<details>
```yaml
name: covers
description: The graph elements this control covers, for example the data stores that
  are encrypted at rest. Absent means the whole system.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
domain_of:
- Control
range: uriorcurie
multivalued: true

```
</details></div>